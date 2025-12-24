# Создание тестовых лог-файлов
sudo mkdir -p /opt/app/logs
sudo sh -c 'for i in {1..5}; do echo "Test log entry $i" >> /opt/app/logs/app$i.log; done'
sudo touch -d "8 days ago" /opt/app/logs/app1.log

# Запуск скрипта
sudo log-archiver --dry-run

# Проверка журнала
journalctl -t log-archiver --since "1 minute ago"

# Запуск обработки
sudo log-archiver

# Проверка результов
ls -la /var/log/archive/
ls -la /opt/app/logs/
