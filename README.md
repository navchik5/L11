# Лабораторная работа №11. CI/CD — непрерывная интеграция, развертывание и доставка

---

## Цель работы

Настроить пайплайн CI/CD в GitHub Actions с публикацией образа в Docker Hub и обновлением ветки `release`, а также развернуть приложение в Minikube через ArgoCD (GitOps).

---

## Ход работы

### 1. Приложение, тесты и ветки
* Подготовлены `server/application.py`, `server/test_application.py`, `server/dockerfile` и `requirements.txt`
* Разработка велась в ветке `dev`, слияние в основную ветку — через Pull Request

### 2. CI/CD в GitHub Actions и Docker Hub
* Настроен CI-workflow (`.github/workflows/cicd.yml`) с проверкой линтером, модульными тестами и тестовой сборкой образа
* Настроен CD-workflow (`.github/workflows/release.yml`): при слиянии в основную ветку образ собирается и пушится в Docker Hub, а метка `release-date` в `server-k8s-manifests/devops-psu.yml` обновляется и отправляется в ветку `release`.

<img width="1431" height="1018" alt="image" src="https://github.com/user-attachments/assets/d168dbe8-e48c-45e0-9918-d77bec7bbb30" />



### 3. ArgoCD и развертывание в Minikube
* В Minikube развёрнут ArgoCD и подключён репозиторий `navchik5/L11` (ветка `release`, путь `server-k8s-manifests`, namespace `devops-psu`)

<img width="1024" height="442" alt="image" src="https://github.com/user-attachments/assets/198ea69f-f0ed-42f3-b4f0-5edd3822551a" />


### 4. Проверка обновления (версия 2)
* В ветку `dev` добавлен `server/index.html` (`Hello! I'm version 2`) и обновлён `server/dockerfile`, после чего изменения прошли через PR в `main` → `release` → ArgoCD
* Проверены поды, сервис и метки через `kubectl`, а также открытие страницы в браузере

<img width="1280" height="535" alt="image" src="https://github.com/user-attachments/assets/c34d7fbe-659f-42a7-94d1-62e71931ec2a" />

<img width="621" height="107" alt="image" src="https://github.com/user-attachments/assets/f10e942a-9723-4f3c-b57c-be63acc8672e" />

---

## Вывод

Настроен и проверен сквозной цикл CI/CD и GitOps: от изменений в ветке `dev` и сборки образа в Docker Hub до синхронизации манифестов из ветки `release` в кластер Minikube через ArgoCD.
