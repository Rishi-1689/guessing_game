# guessing_game

A simple number guessing game built with Streamlit. Guess the secret number (1–9) in 3 attempts!

## Deploy with Docker

### Prerequisites
- [Docker](https://docs.docker.com/get-docker/) installed on your machine

### Steps

**1. Build the image**
```bash
docker build -t guessing-game .
```

**2. Run the container**
```bash
docker run -p 8501:8501 guessing-game
```

**3. Open in your browser**
```
http://localhost:8501
```


To stop it:
```bash
docker stop guessing-game
```

To remove the container:
```bash
docker rm guessing-game
```