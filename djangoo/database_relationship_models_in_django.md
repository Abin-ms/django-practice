![alt text](imagee.png)



### One-to-Many relationship — ForeignKey
---
class Author(models.Model):

    name = models.CharField(max_length=100)

    email = models.EmailField(unique=True)

    def __str__(self):
        return self.name


class Article(models.Model):

    title = models.CharField(max_length=200)

    author = models.ForeignKey(
        Author,
        on_delete=models.CASCADE,
        related_name='articles'
    )

    content = models.TextField()

    def __str__(self):
        return self.title

---

![alt text](image-1.png)
