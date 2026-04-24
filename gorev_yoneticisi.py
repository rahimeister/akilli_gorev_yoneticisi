class Task:
    def __init__(self, title, duration, difficulty, urgency):
        self.title = title
        self.duration = duration
        self.difficulty = difficulty
        self.urgency = urgency
        self.completed = False


    def calculate_score(self):
        return (self.urgency *2+self.difficulty) / self.duration 
    
    def complete_task(self):
        self.completed = True


# Görev Listesi
tasks = []


# Görev ekleme
def add_task():
    title = input("Görev Adı: ")
    duration = float(input("Süre (saat): "))
    difficulty = int(input("Zorluk (1-5): "))
    urgency = int(input("Acilik (1-5): "))

    new_task = Task(title, duration, difficulty, urgency)
    tasks.append(new_task)
    print("Görev başarıyla eklendi.")


# Görevleri listeleme
def list_tasks():
    if not tasks:
        print("Görev bulunmamaktadır.")
        return

    print("\n----Görev Listesi----")
    for i in range(len(tasks)):
        task = tasks[i]
        durum = "Tamamlandı" if task.completed else "Bekliyor "

        print(f"{i} - {task.title} | Puan: {task.calculate_score():.2f} | {durum}")


        
# Öncelik Sıralaması

def sort_tasks():
    if not tasks:
        print("Görev bulunmamaktadır.")
        return
    
    sorted_list = sorted(tasks, key=lambda x: x.calculate_score(), reverse=True)

    print("\n----Görev Listesi (Öncelik Sırasına Göre)----")
    for task in sorted_list:
        print(f"{task.title} -> {task.calculate_score():.2f}")

    bekleyenler = [t for t in sorted_list if not t.completed]
    if bekleyenler:
        oneri = bekleyenler[0]
        print(f"\n>>> Şu an yapman gereken: '{oneri.title}' (Puan: {oneri.calculate_score():.2f})")

# Görev tamamlama
def complete_task():
    list_tasks()
    index = int(input("Tamamlanan görev indexi: "))

    if 0 <= index < len(tasks):
        tasks[index].complete_task()
        print("Görev tamamlandı.")
    else:
        print("Hatalı seçim.")


# Ana Menü
def main_menu():
    while True:
        print("\n----Görev Yönetici----")
        print("1. Görev Ekle")
        print("2. Görevleri Listele")
        print("3. Görevleri Öncelik Sırasına Göre Listele")
        print("4. Görev Tamamla")
        print("5. Çıkış")

        choice = input("Seçiminiz: ")

        if choice == '1':
            add_task()
        elif choice == '2':
            list_tasks()
        elif choice == '3':
            sort_tasks()
        elif choice == '4':
            complete_task()
        elif choice == '5':
            print("Çıkış yapılıyor...")
            break
        else:
            print("Geçersiz seçim, tekrar deneyin.")

if __name__ == "__main__":
    main_menu()


