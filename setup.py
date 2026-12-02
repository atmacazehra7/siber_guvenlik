from setuptools import find_packages, setup

package_name = 'siber_guvenlik'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='ogrenci',
    maintainer_email='ogrenci@todo.todo',
    description='Siber guvenlik alarm projesi',
    license='Apache-2.0',
    extras_require={'test': ['pytest']},
    entry_points={
        'console_scripts': [
            'bekci_run = siber_guvenlik.bekci:main',    # bekci.py dosyasını 'bekci_run' komutu yapar
            'alarm_run = siber_guvenlik.alarm:main',    # alarm.py dosyasını 'alarm_run' komutu yapar
        ],
    },
)
