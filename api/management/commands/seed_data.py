import random
from decimal import Decimal

from django.core.management.base import BaseCommand
from django.utils.text import slugify

from api.models import Category, Product


class Command(BaseCommand):
    help = "Puebla la base de datos con datos de prueba realistas"

    def handle(self, *args, **options):
        self.stdout.write("Limpiando base de datos...")
        Product.objects.all().delete()
        Category.objects.all().delete()

        categories_data = [
            {
                "title": "Electrónica",
                "image": "https://picsum.photos/seed/elect/600/400",
            },
            {
                "title": "Ropa y Calzado",
                "image": "https://picsum.photos/seed/clothing/600/400",
            },
            {"title": "Hogar", "image": "https://picsum.photos/seed/home/600/400"},
            {"title": "Deportes", "image": "https://picsum.photos/seed/sports/600/400"},
            {"title": "Juguetes", "image": "https://picsum.photos/seed/toys/600/400"},
        ]

        categories = []
        for cat_data in categories_data:
            category = Category.objects.create(**cat_data)
            categories.append(category)
            self.stdout.write(f"Categoría creada: {category.title}")

        products_info = {
            "Electrónica": [
                ("Smartphone X1", "Último modelo con pantalla OLED y 128GB."),
                ("Laptop Pro 15", "Potente laptop para diseño y programación."),
                (
                    "Audífonos Noise-Cancelling",
                    "Cancelación de ruido activa y sonido HD.",
                ),
                ("Smartwatch Sport", "Rastreador de actividad y notificaciones."),
                ('Monitor 4K 27"', "Resolución Ultra HD para profesionales."),
                ("Tablet Tab S", "Ligera y potente para productividad."),
                ("Cámara Mirrorless", "Captura momentos con calidad profesional."),
                ("Bocina Bluetooth", "Sonido potente y resistente al agua."),
                ("Teclado Mecánico RGB", "Interruptores táctiles para gaming."),
                ("Ratón Ergonómico", "Precisión y comodidad para largas jornadas."),
            ],
            "Ropa y Calzado": [
                ("Camiseta Básica", "100% algodón, disponible en varios colores."),
                ("Jeans Slim Fit", "Corte moderno y mezclilla resistente."),
                ("Zapatillas Running", "Amortiguación superior para corredores."),
                ("Chaqueta Cortavientos", "Ideal para actividades al aire libre."),
                ("Vestido de Verano", "Fresco y ligero con estampado floral."),
                ("Sudadera con Capucha", "Cómoda y cálida para el día a día."),
                ("Pantalones Cortos", "Para el gimnasio o descanso."),
                ("Botas de Cuero", "Estilo clásico y durabilidad."),
                ("Sombrero de Sol", "Protección con estilo para la playa."),
                ("Calcetines Deportivos", "Pack de 3 pares transpirables."),
            ],
            "Hogar": [
                ("Cafetera Espresso", "Prepara café como un barista en casa."),
                ("Aspiradora Robot", "Limpieza automática programable."),
                ("Juego de Cuchillos 5 pzs", "Acero inoxidable de alta calidad."),
                ("Lámpara LED Moderna", "Luz ajustable para lectura y ambiente."),
                ("Sartén Antiadherente", "Cocina saludable sin que se pegue nada."),
                ("Licuadora de Alta Potencia", "Perfecta para batidos y salsas."),
                ("Organizador de Zapatos", "Ahorra espacio en tu clóset."),
                ("Juego de Sábanas Algodón", "Suavidad y frescura para tu descanso."),
                ("Difusor de Aromas", "Crea un ambiente relajante."),
                ("Báscula Digital de Cocina", "Precisión para tus recetas."),
            ],
            "Deportes": [
                ("Tapete de Yoga", "Antideslizante y cómodo."),
                ("Mesa de Ping Pong", "Diversión para toda la familia."),
                ("Balón de Fútbol N5", "Calidad profesional para entrenamiento."),
                ("Mesa de Billar", "Elegante y de tamaño estándar."),
                ("Set de Pesas 10kg", "Ideal para fortalecer músculos en casa."),
                ("Bicicleta Estática", "Quema calorías sin salir de casa."),
                ("Raqueta de Pádel", "Fibra de carbono para mejor control."),
                ("Gorra Deportiva", "Transpirable y ajustable."),
                ("Cuerda para Saltar", "Mango ergonómico y cable ajustable."),
                ("Guantes de Boxeo", "Protección y confort para tus manos."),
            ],
            "Juguetes": [
                ("Bloques de Construcción", "Set de 500 piezas para imaginar."),
                ("Carro a Control Remoto", "Todoterreno de alta velocidad."),
                ("Muñeca con Accesorios", "Incluye ropita y set de té."),
                ("Rompecabezas 1000 pzs", "Desafío mental con imagen de paisaje."),
                ("Kit de Ciencias", "Experimentos educativos y divertidos."),
                ("Juego de Mesa Familiar", "Estrategia y risas garantizadas."),
                ("Peluche Gigante", "Suave y tierno compañero."),
                ("Avión de Juguete", "Con luces y sonidos reales."),
                ("Piscina de Pelotas", "Diversión segura para los más pequeños."),
                ("Telescopio para Niños", "Explora las estrellas y planetas."),
            ],
        }

        total_products = 0
        for category in categories:
            items = products_info.get(category.title, [])
            for i in range(12):  # Create 12 products per category (60 total)
                # Cycle through names or generate slightly different ones
                name_base, desc = items[i % len(items)]
                title = f"{name_base} {i + 1}" if i >= len(items) else name_base

                price = Decimal(random.uniform(10.0, 500.0)).quantize(Decimal("0.00"))

                # About 40% of products have a fake_price (discount)
                fake_price = None
                if random.random() < 0.4:
                    # Fake price should be higher than real price
                    fake_price = (price * Decimal(random.uniform(1.1, 1.5))).quantize(
                        Decimal("0.00")
                    )

                # Unique seed for each image
                img_seed = slugify(title) + str(i)
                image_url = f"https://picsum.photos/seed/{img_seed}/600/400"

                Product.objects.create(
                    title=title,
                    description=desc,
                    price=price,
                    fake_price=fake_price,
                    image=image_url,
                    category=category,
                    is_active=True,
                )
                total_products += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"¡Éxito! Se crearon {len(categories)} categorías y {total_products} productos."
            )
        )
