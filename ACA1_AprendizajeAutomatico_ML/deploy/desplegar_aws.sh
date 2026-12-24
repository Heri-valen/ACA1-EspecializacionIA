#!/usr/bin/env bash
# Despliegue del backend del ACA 1 (API de inferencia) en AWS.
#
# Ruta: Amazon ECS Express Mode sobre Fargate (el sustituto oficial de
# App Runner, cerrado a clientes nuevos) + imagen en Amazon ECR.
#
# Referencia: https://docs.aws.amazon.com/AmazonECS/latest/developerguide/express-service-getting-started.html
#
# Uso:
#   ./desplegar_aws.sh                 # flujo completo
#   REGION=us-east-1 ./desplegar_aws.sh
#
# La región por defecto es us-east-2 (Ohio), la misma en la que se crea la
# app de Amplify Hosting; así el frontend y el backend quedan en la misma
# región.
#
# Requisitos: AWS CLI con credenciales válidas (ver README_DESPLIEGUE.md),
# Docker corriendo y el repositorio clonado.

set -euo pipefail

REGION="${REGION:-us-east-2}"
REPOSITORIO_ECR="${REPOSITORIO_ECR:-aca1-riesgo}"
SERVICIO_ECS="${SERVICIO_ECS:-aca1-riesgo}"
IMAGEN_LOCAL="aca1-riesgo"
PUERTO_APP=8000
RUTA_SALUD="/api/salud"

RAIZ="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"   # ACA1_AprendizajeAutomatico_ML

echo "==> Región: ${REGION}"

# --------------------------------------------------------------------------- #
# 1. Preflight: credenciales y cuenta
# --------------------------------------------------------------------------- #
echo "==> Verificando credenciales de AWS..."
aws sts get-caller-identity --output json
CUENTA="$(aws sts get-caller-identity --query Account --output text)"
echo "    Cuenta: ${CUENTA}"

# --------------------------------------------------------------------------- #
# 2. Repositorio ECR
# --------------------------------------------------------------------------- #
echo "==> Comprobando el repositorio ECR ${REPOSITORIO_ECR}..."
if aws ecr describe-repositories --repository-names "${REPOSITORIO_ECR}" >/dev/null 2>&1; then
  echo "    Ya existe."
else
  aws ecr create-repository \
    --repository-name "${REPOSITORIO_ECR}" \
    --image-scanning-configuration scanOnPush=true \
    --region "${REGION}"
  echo "    Creado."
fi

REGISTRO="$(aws ecr describe-repositories --repository-names "${REPOSITORIO_ECR}" \
  --query 'repositories[0].repositoryUri' --output text)"
echo "    URI: ${REGISTRO}"

# --------------------------------------------------------------------------- #
# 3. Autenticación de Docker contra ECR
# --------------------------------------------------------------------------- #
echo "==> Iniciando sesión en ECR..."
aws ecr get-login-password --region "${REGION}" \
  | docker login --username AWS --password-stdin "${REGISTRO%%/*}"

# --------------------------------------------------------------------------- #
# 4. Construcción y publicación de la imagen
# --------------------------------------------------------------------------- #
echo "==> Construyendo la imagen (contexto: ${RAIZ})..."
# La imagen se compila para linux/amd64 a propósito. Fargate en us-east-2 corre
# X86_64 por defecto: si la imagen se compila para arm64 (que es lo que hace
# Docker Desktop en un Mac con Apple Silicon), la tarea arranca y muere con
# "exec /usr/bin/sh: exec format error".
docker build --platform linux/amd64 \
  -f "${RAIZ}/deploy/Dockerfile" -t "${IMAGEN_LOCAL}:latest" "${RAIZ}"

echo "==> Publicando la imagen en ECR..."
docker tag "${IMAGEN_LOCAL}:latest" "${REGISTRO}:latest"
docker push "${REGISTRO}:latest"

# --------------------------------------------------------------------------- #
# 5. Roles IAM
#    ecsTaskExecutionRole            → la tarea extrae la imagen de ECR
#    ecsInfrastructureRoleForExpressServices → ECS crea ALB, security groups,
#                                       certificados y autoescalado
# --------------------------------------------------------------------------- #
crear_rol() {
  local nombre="$1" politica="$2" servicio="$3"
  if aws iam get-role --role-name "${nombre}" >/dev/null 2>&1; then
    echo "    El rol ${nombre} ya existe."
    return
  fi
  echo "    Creando el rol ${nombre}..."
  aws iam create-role --role-name "${nombre}" \
    --assume-role-policy-document "{\"Version\":\"2012-10-17\",\"Statement\":[{\"Effect\":\"Allow\",\"Principal\":{\"Service\":\"${servicio}\"},\"Action\":\"sts:AssumeRole\"}]}"
  # La política gestionada puede vivir en dos rutas; se prueban las dos.
  aws iam attach-role-policy --role-name "${nombre}" \
    --policy-arn "arn:aws:iam::aws:policy/service-role/${politica}" 2>/dev/null \
  || aws iam attach-role-policy --role-name "${nombre}" \
    --policy-arn "arn:aws:iam::aws:policy/${politica}"
}

echo "==> Preparando los roles IAM..."
crear_rol "ecsTaskExecutionRole" "AmazonECSTaskExecutionRolePolicy" "ecs-tasks.amazonaws.com"
crear_rol "ecsInfrastructureRoleForExpressServices" "AmazonECSInfrastructureRoleforExpressGatewayServices" "ecs.amazonaws.com"

# Los roles son eventualmente consistentes: recién creados, ECS puede fallar
# con "Cannot assume role" durante el primer minuto. Se espera antes de crear
# el servicio.
echo "==> Esperando 60 s a que los roles IAM se propaguen..."
sleep 60

# --------------------------------------------------------------------------- #
# 6. Servicio ECS Express Mode
# --------------------------------------------------------------------------- #
ARN_SERVICIO="arn:aws:ecs:${REGION}:${CUENTA}:service/default/${SERVICIO_ECS}"

if aws ecs describe-express-gateway-service --service-arn "${ARN_SERVICIO}" \
     --region "${REGION}" >/dev/null 2>&1; then
  echo "==> El servicio ${SERVICIO_ECS} ya existe: se actualiza la imagen."
  aws ecs update-express-gateway-service \
    --service-arn "${ARN_SERVICIO}" \
    --primary-container "image=${REGISTRO}:latest,containerPort=${PUERTO_APP}" \
    --region "${REGION}"
else
  echo "==> Creando el servicio ECS Express Mode ${SERVICIO_ECS}..."
  aws ecs create-express-gateway-service \
    --execution-role-arn "arn:aws:iam::${CUENTA}:role/ecsTaskExecutionRole" \
    --infrastructure-role-arn "arn:aws:iam::${CUENTA}:role/ecsInfrastructureRoleForExpressServices" \
    --primary-container "{
      \"image\": \"${REGISTRO}:latest\",
      \"containerPort\": ${PUERTO_APP},
      \"environment\": [
        {\"name\": \"PORT\", \"value\": \"${PUERTO_APP}\"}
      ]
    }" \
    --service-name "${SERVICIO_ECS}" \
    --health-check-path "${RUTA_SALUD}" \
    --scaling-target '{"minTaskCount":1,"maxTaskCount":2}' \
    --cpu '512' \
    --memory '1024' \
    --region "${REGION}"
fi

echo "==> Estado del servicio (ACTIVE = sirviendo tráfico):"
aws ecs describe-express-gateway-service --service-arn "${ARN_SERVICIO}" \
  --region "${REGION}" \
  --query 'service.activeConfigurations[0].ingressPaths[0].endpoint' --output text

cat <<'EOF'

==> Listo. Para ver la URL pública:
    aws ecs describe-express-gateway-service \
      --service-arn arn:aws:ecs:<region>:<cuenta>:service/default/aca1-riesgo \
      --query 'service.activeConfigurations[0].ingressPaths[0].endpoint' --output text

   Comprueba que responde:
    curl <URL>/api/salud

   El aprovisionamiento tarda 3-5 minutos: la primera respuesta puede fallar
   hasta que la tarea esté en marcha.
EOF
