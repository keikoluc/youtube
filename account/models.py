import uuid

from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.

class User(AbstractUser):
    pass

class Product(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField()
    # stock bu maxsulotni omborda bor yoki yuqligini bilish uchun ishlatiladi,
    # PositiveIntegerField bu esa faqat butun yozish uchun ishlatiladi
    image = models.ImageField(upload_to='products/', null=True, blank=True)

    @property
    def in_stock(self):
        return self.stock > 0
    # @prpperty bundan true yoki false qaytadi in_stock ichia stock bor.
    def __str__(self):
        return self.title


class Order(models.Model):
    class StatusChoices(models.TextChoices):
        PENDING = "PENDING"
        CONFIRMED = "CONFIRMED"
        CANCELLED = "CANCELLED"
    # Bu buyurtma holatini tanlash uchun enum (tanlovlar ro‘yxati).
    # models.TextChoices — Django’ning maxsus klassi bo‘lib,
    # choices maydonini oson boshqarish uchun ishlatiladi.
    # Uchta holat mavjud:
    # PENDING — buyurtma yaratilgan, lekin tasdiqlanmagan.
    # CONFIRMED — tasdiqlangan, jo‘natishga tayyor yoki yo‘lda.
    # CANCELLED — bekor qilingan.

    order_id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    # UUIDField — bu unikal identifikator (masalan: a12f3e45-... kabi).
    #     primary_key=True → bu modelning asosiy kaliti (id) sifatida ishlatiladi.
    #     default=uuid.uuid4 → har bir yangi buyurtma uchun avtomatik ravishda yangi UUID yaratiladi.
    #     Nega kerak? — Oddiy raqamli ID (1, 2, 3) o‘rniga UUID xavfsizroq,
    #     chunki u tahmin qilib bo‘lmaydi
    #     (ko‘p foydalanuvchilar bo‘lganda yoki API ishlaganda muhim).

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(
        max_length=30,
        choices=StatusChoices.choices,
        default=StatusChoices.PENDING,
    )
    product = models.ManyToManyField(Product, through="OrderItem", related_name="orders")
    # ManyToManyField — bitta buyurtmada bir nechta mahsulot bo‘lishi,
    # va bitta mahsulot bir nechta buyurtmalarga kirishi mumkin.
    # through="OrderItem" → bog‘lanish jadvali sifatida OrderItem ishlatiladi
    # (bu yerda qancha mahsulot va qancha miqdor yoziladi).
    # related_name="orders" → mahsulotdan buyurtmalarga o‘tishda
    # product.orders.all() deb chaqirish mumkin.
    # Nega kerak? — Bitta buyurtmada bir nechta mahsulot bo‘lishi odatiy hol.


    def __str__(self):
        return f'order {self.order_id} by {self.user.username}'

class OrderItem(models.Model):
    # . OrderItem modeli — bu buyurtmadagi bitta mahsulotning detali.
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="items",
    # Qaysi buyurtmaga tegishli ekanligini ko‘rsatadi.
    # CASCADE → buyurtma o‘chirilsa, unga tegishli barcha mahsulotlar ham o‘chadi.
    )
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    # Qaysi mahsulot ekanligini ko‘rsatadi.
    # CASCADE → mahsulot o‘chirilsa, buyurtmadagi bu mahsulot yozuvi ham o‘chadi
    quantity = models.PositiveIntegerField()
    # Necha dona mahsulot buyurtma qilinganini ko‘rsatadi.
    # PositiveIntegerField → 0 yoki manfiy bo‘lishi mumkin emas.

    @property
    def item_subtotal(self):
        return self.quantity * self.product.price
    # Har bir mahsulot uchun oraliq summani hisoblaydi.
    # Masalan: 3 dona × 10 000 so‘m = 30 000 so‘m.
    # Bu faqat hisob-kitob uchun ishlatiladi, bazada saqlanmaydi.
    def __str__(self):
        return f'{self.product.title} - {self.quantity} in Order {self.order.order_id}'

class Blog(models.Model):
    blog_title = models.CharField(max_length=100)
    blog_description = models.TextField()
    category = models.ForeignKey(Categiry, on_delete=models.SET_NULL, null=True,related_name='category')
    post_date = models.DateTimeField(auto_now_add=True)
    is_public = models.BooleanField(default=True)
    slug = models.SlugField(max_length=1000,null=True,blank=True)

    def __str__(self):
        return self.blog_title


    #
    # def save(self, *args, **kwargs):
    #     if not self.slug:
    #         self.slug=slugify(self.blog_title)
    #     return super().save(*args, **kwargs)