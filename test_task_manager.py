import unittest
import os
import tempfile
from task_manager import Task, TaskManager

class TestTaskManager(unittest.TestCase):
    
    def setUp(self):
        # Создаем временный файл для тестов
        self.temp_file = tempfile.mktemp()
        self.manager = TaskManager(self.temp_file)
    
    def tearDown(self):
        # Удаляем временный файл после тестов
        if os.path.exists(self.temp_file):
            os.remove(self.temp_file)
    
    def test_add_task(self):
        task = self.manager.add_task("Test task", "Test description", 2)
        self.assertEqual(task.title, "Test task")
        self.assertEqual(task.description, "Test description")
        self.assertEqual(task.priority, 2)
        self.assertFalse(task.completed)
    
    def test_complete_task(self):
        task = self.manager.add_task("Test task")
        self.manager.complete_task(task.id)
        completed_task = self.manager.get_task(task.id)
        self.assertTrue(completed_task.completed)
    
    def test_delete_task(self):
        task = self.manager.add_task("Test task")
        self.assertTrue(self.manager.delete_task(task.id))
        self.assertIsNone(self.manager.get_task(task.id))
    
    def test_save_and_load(self):
        # Добавляем задачу и сохраняем
        task = self.manager.add_task("Test task", "Test description", 3)
        
        # Создаем новый менеджер с тем же файлом
        new_manager = TaskManager(self.temp_file)
        loaded_task = new_manager.get_task(task.id)
        
        self.assertIsNotNone(loaded_task)
        self.assertEqual(loaded_task.title, "Test task")
        self.assertEqual(loaded_task.description, "Test description")
        self.assertEqual(loaded_task.priority, 3)

if __name__ == '__main__':
    unittest.main()


