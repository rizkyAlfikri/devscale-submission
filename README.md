## Docker Deploy

### BUILD

```bash
docker build -t <username>/<appname> .
# docker build -t rizktalfikri/devscale-submission .
```

### RUN

```bash
docker run -p 8000:8000 --name <appname> <username>/<appname>
# docker run -p 8000:8000 --name myapp -d rizktalfikri/devscale-submission    
```