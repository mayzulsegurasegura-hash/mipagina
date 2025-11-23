<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Mi Sitio Web</title>

    <!-- Bootstrap e Iconos -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.css" rel="stylesheet">

    <style>
        body {
            margin: 0;
            padding: 0;
            font-family: "Georgia", serif;
            background-color: #ffffff;
            color: #202122;
        }

        /* Barra superior */
        .top-bar {
            position: absolute;
            top: 0;
            width: 100%;
            text-align: center;
            z-index: 10;
            padding-top: 20px;
            background: rgba(0, 0, 0, 0.3);
        }

        .search-bar {
            display: flex;
            align-items: center;
            justify-content: center;
            border: 2px solid white;
            border-radius: 40px;
            padding: 6px 15px;
            width: 70%;
            max-width: 700px;
            margin: 0 auto 10px;
            background: rgba(255, 255, 255, 0.1);
            color: white;
        }

        .search-bar input {
            flex: 1;
            border: none;
            outline: none;
            background: transparent;
            color: white;
            font-style: italic;
        }

        .search-bar input::placeholder {
            color: rgba(255, 255, 255, 0.8);
        }

        .menu-links {
            display: flex;
            justify-content: center;
            gap: 25px;
            flex-wrap: wrap;
        }

        .menu-links a {
            color: white;
            font-size: 18px;
            text-decoration: none;
            font-style: italic;
        }

        .menu-links a:hover {
            color: #00e09d;
        }
    </style>
</head>

<body>

    <!-- Barra superior -->
    <div class="top-bar">
        <div class="search-bar">
            <i class="bi bi-search"></i>
            <input type="text" placeholder="Buscar...">
            <i class="bi bi-mic"></i>
        </div>

        <div class="menu-links">
            <a href="saludmental.php">Salud Mental</a>
            <a href="tecnologia.php">Tecnología</a>
            <a href="ciberseguridad.php">Ciberseguridad</a>
        </div>
    </div>