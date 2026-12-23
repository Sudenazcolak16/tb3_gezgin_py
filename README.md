# TurtleBot3 - Haritada Beş Noktaya Gezinme (tb3_gezgin_py)

Bu proje, ROS 2 Humble ve Nav2 (`nav2_simple_commander`) kullanılarak `turtlebot3_world` ortamında çıkarılan harita üzerinde robotun 5 farklı noktaya sırayla otonom olarak gitmesini sağlar.

## Kullanılan Komutlar

### 1. Paketi Derleme
```bash
cd ~/ros2_ws
colcon build --packages-select tb3_gezgin_py
source install/setup.bash
```

### 2. Gazebo Simülasyonunu Başlatma
```bash
export TURTLEBOT3_MODEL=waffle
ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
```

### 3. Kaydedilen Harita ile Nav2 ve RViz2 Başlatma
```bash
export TURTLEBOT3_MODEL=waffle
ros2 launch turtlebot3_navigation2 navigation2.launch.py use_sim_time:=True map:=$HOME/map.yaml
```

### 4. Beş Nokta Navigasyon Düğümünü Çalıştırma
```bash
source ~/ros2_ws/install/setup.bash
ros2 launch tb3_gezgin_py gezgin.launch.py
```

## Ekran Görüntüleri

### RViz2 Harita ve Navigasyon Görünümü
![RViz2 Harita ve Navigasyon](rviz_harita.png)

### Terminal Çıktısı (5 Nokta Tamamlandı)
![Terminal Sonuç](terminal_sonuc.png)
