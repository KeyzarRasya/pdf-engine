# PDF Engine

This project generates PDF reports from HTML templates.

## Running the project

To run the project, you can use Docker Compose.

```bash
docker-compose up -d
```

This will build the Docker image and run the container in detached mode.

## Updating the project

If there are any changes to the code, you will need to rebuild the Docker image and restart the container.

```bash
docker-compose down
docker-compose up -d --build
```

This will stop and remove the existing container, rebuild the image with the latest changes, and start a new container.

## Note
Report_Agustus.json merupakan file json yang sudah diubah, format.py merupakan Report_Agustus.json yang menghighlight perubahan pada struktur JSON
