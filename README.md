# Leads Tracker — Sistema de Gestión de Contactos

Flask + Tailwind CSS + MySQL (AWS RDS) desplegado en EC2.

---

## Despliegue en EC2 (paso a paso)

### 1. Conectarse a la instancia
```bash
ssh -i tu-key.pem ubuntu@<IP-ELASTICA>
```

### 2. Instalar dependencias del sistema
```bash
sudo apt update && sudo apt install -y python3-pip python3-venv git mysql-client
```

### 3. Clonar el repositorio
```bash
git clone https://github.com/tu-usuario/leads-tracker.git
cd leads-tracker
```

### 4. Crear entorno virtual e instalar paquetes
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 5. Configurar variables de entorno
```bash
cp .env.example .env
nano .env   # editar con tus datos de RDS
```

### 6. Crear la base de datos en RDS
```bash
mysql -h <RDS-ENDPOINT> -u admin -p < setup.sql
```

### 7. Ejecutar la app
```bash
# Desarrollo / prueba rápida
python app.py

# Producción (recomendado)
gunicorn -w 2 -b 0.0.0.0:5000 app:app
```

### 8. Acceso
Abrir en navegador: `http://<IP-ELASTICA>:5000`

> Asegúrate de que el Security Group del EC2 tenga el puerto **5000** abierto (TCP inbound).
> El Security Group del RDS debe permitir conexiones desde el EC2 (puerto 3306).
