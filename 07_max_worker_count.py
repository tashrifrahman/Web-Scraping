# CPU = logical core = 8 * 2 = 16 workers - CPU limit
# ram = 12 workers
# recommended = min(cpu, ram)
import multiprocessing
import psutil
from selenium import webdriver
from selenium.webdriver.common.by import By
import time 


def selenium_measure():
      driver = webdriver.Chrome()
      time.sleep(2)
      pid = driver.service.process.pid
      ram_pid = psutil.Process(pid)
      final_ram_process = ram_pid.memory_info().rss

      print(f"Final Ram Process : {final_ram_process}")

      for child in ram_pid.children(recursive=True):
            print(child,child.memory_info().rss)
            final_ram_process = final_ram_process + child.memory_info().rss
      return final_ram_process

def estimate_workers():
      logical_cores = multiprocessing.cpu_count()

    # Dynamic CPU factor
      cpu_percent = psutil.cpu_percent(interval=2)
      cpu_load_factor = max(1, 2 - (cpu_percent / 100))
      max_cpu = logical_cores * cpu_load_factor

     # Static CPU factor
     # max_cpu = logical_cores * 1.5

      ram_GB = psutil.virtual_memory().total / (1024**3)  #bytes to GB convert
      

      #Dynamic Approach
      ram_selenium = selenium_measure() / (1024**3)
      max_ram = ram_GB / ram_selenium
      
      # Static Approach
      # max_ram = ram_GB / 0.5


      safe_usage = min(max_ram, max_cpu)

      print(f"Logical_Cores : {logical_cores}, \nMax_CPU : {max_cpu}, \nRAM_GB : {ram_GB}, \nSafe_Usage : {safe_usage}, \nRam_Selenium : {ram_selenium}")


estimate_workers()

#Another shortcut Method to find how many CPU Cores in my laptop
"""
import os
print("CPU cores:", os.cpu_count())
"""

