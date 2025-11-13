import json
import os
from datetime import datetime
from typing import List, Dict, Optional

class Task:
    """Класс для представления задачи"""
    
    def __init__(self, title: str, description: str = "", priority: int = 1):
        self.id = int(datetime.now().timestamp() * 1000)  # Уникальный ID
        self.title = title
        self.description = description
        self.priority = priority  # 1-низкий, 2-средний, 3-высокий
        self.created_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.completed = False
        self.completed_date = None
    
    def to_dict(self) -> Dict:
        """Преобразование задачи в словарь для сериализации"""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'priority': self.priority,
            'created_date': self.created_date,
            'completed': self.completed,
            'completed_date': self.completed_date
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> 'Task':
        """Создание задачи из словаря"""
        task = cls(data['title'], data['description'], data['priority'])
        task.id = data['id']
        task.created_date = data['created_date']
        task.completed = data['completed']
        task.completed_date = data['completed_date']
        return task
    
    def mark_completed(self):
        """Отметка задачи как выполненной"""
        self.completed = True
        self.completed_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def __str__(self) -> str:
        status = "✓" if self.completed else "✗"
        priority_str = {1: "Низкий", 2: "Средний", 3: "Высокий"}[self.priority]
        return f"{self.id}: [{status}] {self.title} (Приоритет: {priority_str})"

class TaskManager:
    """Класс для управления задачами"""
    
    def __init__(self, storage_file: str = "tasks.json"):
        self.tasks: List[Task] = []
        self.storage_file = storage_file
        self.load_tasks()
    
    def add_task(self, title: str, description: str = "", priority: int = 1) -> Task:
        """Добавление новой задачи"""
        if priority not in [1, 2, 3]:
            raise ValueError("Приоритет должен быть 1, 2 или 3")
        
        task = Task(title, description, priority)
        self.tasks.append(task)
        self.save_tasks()
        return task
    
    def get_task(self, task_id: int) -> Optional[Task]:
        """Получение задачи по ID"""
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def complete_task(self, task_id: int) -> bool:
        """Отметка задачи как выполненной"""
        task = self.get_task(task_id)
        if task:
            task.mark_completed()
            self.save_tasks()
            return True
        return False
    
    def delete_task(self, task_id: int) -> bool:
        """Удаление задачи"""
        task = self.get_task(task_id)
        if task:
            self.tasks.remove(task)
            self.save_tasks()
            return True
        return False
    
    def get_all_tasks(self) -> List[Task]:
        """Получение всех задач"""
        return self.tasks.copy()
    
    def get_pending_tasks(self) -> List[Task]:
        """Получение невыполненных задач"""
        return [task for task in self.tasks if not task.completed]
    
    def get_completed_tasks(self) -> List[Task]:
        """Получение выполненных задач"""
        return [task for task in self.tasks if task.completed]
    
    def save_tasks(self):
        """Сохранение задач в файл"""
        tasks_data = [task.to_dict() for task in self.tasks]
        with open(self.storage_file, 'w', encoding='utf-8') as f:
            json.dump(tasks_data, f, ensure_ascii=False, indent=2)
    
    def load_tasks(self):
        """Загрузка задач из файла"""
        if os.path.exists(self.storage_file):
            try:
                with open(self.storage_file, 'r', encoding='utf-8') as f:
                    tasks_data = json.load(f)
                    self.tasks = [Task.from_dict(data) for data in tasks_data]
            except (json.JSONDecodeError, KeyError):
                # Если файл поврежден, начинаем с пустого списка
                self.tasks = []

class UserInterface:
    """Класс для взаимодействия с пользователем"""
    
    def __init__(self):
        self.task_manager = TaskManager()
    
    def display_menu(self):
        """Отображение главного меню"""
        print("\n" + "="*50)
        print("           МЕНЕДЖЕР ЗАДАЧ")
        print("="*50)
        print("1. Показать все задачи")
        print("2. Показать невыполненные задачи")
        print("3. Показать выполненные задачи")
        print("4. Добавить задачу")
        print("5. Отметить задачу как выполненную")
        print("6. Удалить задачу")
        print("7. Выйти")
        print("="*50)
    
    def show_all_tasks(self):
        """Показать все задачи"""
        tasks = self.task_manager.get_all_tasks()
        if not tasks:
            print("\nНет задач.")
            return
        
        print("\nВСЕ ЗАДАЧИ:")
        for task in tasks:
            print(f"  {task}")
            if task.description:
                print(f"    Описание: {task.description}")
            print(f"    Создана: {task.created_date}")
            if task.completed:
                print(f"    Выполнена: {task.completed_date}")
    
    def show_pending_tasks(self):
        """Показать невыполненные задачи"""
        tasks = self.task_manager.get_pending_tasks()
        if not tasks:
            print("\nНет невыполненных задач.")
            return
        
        print("\nНЕВЫПОЛНЕННЫЕ ЗАДАЧИ:")
        for task in tasks:
            print(f"  {task}")
            if task.description:
                print(f"    Описание: {task.description}")
    
    def show_completed_tasks(self):
        """Показать выполненные задачи"""
        tasks = self.task_manager.get_completed_tasks()
        if not tasks:
            print("\nНет выполненных задач.")
            return
        
        print("\nВЫПОЛНЕННЫЕ ЗАДАЧИ:")
        for task in tasks:
            print(f"  {task}")
            print(f"    Выполнена: {task.completed_date}")
    
    def add_task_interactive(self):
        """Интерактивное добавление задачи"""
        print("\nДОБАВЛЕНИЕ НОВОЙ ЗАДАЧИ:")
        
        title = input("Введите название задачи: ").strip()
        if not title:
            print("Название задачи не может быть пустым!")
            return
        
        description = input("Введите описание задачи (необязательно): ").strip()
        
        while True:
            try:
                priority = int(input("Введите приоритет (1-низкий, 2-средний, 3-высокий): "))
                if priority in [1, 2, 3]:
                    break
                else:
                    print("Приоритет должен быть 1, 2 или 3!")
            except ValueError:
                print("Введите корректное число!")
        
        task = self.task_manager.add_task(title, description, priority)
        print(f"\nЗадача добавлена! ID: {task.id}")
    
    def complete_task_interactive(self):
        """Интерактивное завершение задачи"""
        pending_tasks = self.task_manager.get_pending_tasks()
        if not pending_tasks:
            print("\nНет невыполненных задач для завершения.")
            return
        
        print("\nНЕВЫПОЛНЕННЫЕ ЗАДАЧИ:")
        for task in pending_tasks:
            print(f"  {task}")
        
        try:
            task_id = int(input("\nВведите ID задачи для отметки как выполненной: "))
            if self.task_manager.complete_task(task_id):
                print("Задача отмечена как выполненная!")
            else:
                print("Задача с таким ID не найдена!")
        except ValueError:
            print("Введите корректный ID!")
    
    def delete_task_interactive(self):
        """Интерактивное удаление задачи"""
        tasks = self.task_manager.get_all_tasks()
        if not tasks:
            print("\nНет задач для удаления.")
            return
        
        print("\nВСЕ ЗАДАЧИ:")
        for task in tasks:
            print(f"  {task}")
        
        try:
            task_id = int(input("\nВведите ID задачи для удаления: "))
            if self.task_manager.delete_task(task_id):
                print("Задача удалена!")
            else:
                print("Задача с таким ID не найдена!")
        except ValueError:
            print("Введите корректный ID!")
    
    def run(self):
        """Основной цикл программы"""
        print("Добро пожаловать в Менеджер задач!")
        
        while True:
            self.display_menu()
            
            choice = input("Выберите действие (1-7): ").strip()
            
            if choice == '1':
                self.show_all_tasks()
            elif choice == '2':
                self.show_pending_tasks()
            elif choice == '3':
                self.show_completed_tasks()
            elif choice == '4':
                self.add_task_interactive()
            elif choice == '5':
                self.complete_task_interactive()
            elif choice == '6':
                self.delete_task_interactive()
            elif choice == '7':
                print("\nДо свидания!")
                break
            else:
                print("\nНеверный выбор! Попробуйте снова.")
            
            input("\nНажмите Enter для продолжения...")

def main():
    """Главная функция"""
    try:
        ui = UserInterface()
        ui.run()
    except KeyboardInterrupt:
        print("\n\nПрограмма прервана пользователем.")
    except Exception as e:
        print(f"\nПроизошла ошибка: {e}")

if __name__ == "__main__":
    main()
