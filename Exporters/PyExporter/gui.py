from PySide6.QtWidgets import QLineEdit, QFileDialog, QWidget, QDialog, QDialogButtonBox, QVBoxLayout, QHBoxLayout, QComboBox, QLabel, QPushButton
import supriya_midi as midi

class MMMDeviceDialog(QDialog):
    def __init__(self, parent, device_info: dict | None, defaults: dict):
        super().__init__(parent)

        devices = []
        devices.append("default")
        if device_info:
            for device in device_info:
                devices.append(device)
        
        self.dev_info = device_info
        self.setWindowTitle("MMMAudio: Device Settings")

        self.resize(400, 180)

        container = QWidget()
        v_layout = QVBoxLayout()


        device_layout = QHBoxLayout()

        device_list_text = QLabel("Devices: ")
        device_layout.addWidget(device_list_text)

        self.device_combo = QComboBox()
        self.device_combo.addItems(devices)
        self.device_combo.setCurrentIndex(devices.index(defaults["in_device"]))

        device_layout.addWidget(self.device_combo)

        v_layout.addLayout(device_layout)

        block_layout = QHBoxLayout()

        block_list_text = QLabel("Block Size: ")
        block_layout.addWidget(block_list_text)

        blocks = [str(pow(2, i+6)) for i in range(8)]
        self.block_combo = QComboBox()
        self.block_combo.addItems(blocks)
        self.block_combo.setCurrentIndex(blocks.index(str(defaults["blocksize"])))
        block_layout.addWidget(self.block_combo)

        v_layout.addLayout(block_layout)

        midi_layout = QHBoxLayout()

        midi_list_text = QLabel("Midi In: ")
        midi_layout.addWidget(midi_list_text)

        self.midi_combo = QComboBox()
        self.midi_combo.addItems(midi.list_ports())
        self.midi_combo.setCurrentIndex(defaults["midi_in"])
        midi_layout.addWidget(self.midi_combo)

        v_layout.addLayout(midi_layout)

        buttons = (QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
        self.buttonBox = QDialogButtonBox(buttons)
        self.buttonBox.accepted.connect(self.accept)
        self.buttonBox.rejected.connect(self.reject)
        v_layout.addWidget(self.buttonBox)
        self.setLayout(v_layout)

    def get_output(self):
        return self.device_combo.currentText(), int(self.block_combo.currentText()), self.midi_combo.currentText()

    
class BuildDialog(QDialog):

    def __init__(self, rebuild = False):
        super().__init__()
        self.setWindowTitle("MMMAudio: PyInstaller Export")
        self.bins = []
        
        if rebuild:
            self.resize(600, 100)
        else:
            self.resize(600, 200)

        container = QWidget()
        v_layout = QVBoxLayout()


        path_layout = QHBoxLayout()

        path_text = QLabel("Path to Project Directory: ")
        path_layout.addWidget(path_text)

        self.path_line = QLineEdit()

        path_layout.addWidget(self.path_line)

        self.path_button = QPushButton()
        self.path_button.clicked.connect(self.path_push)
        self.path_button.setText("Browse...")

        path_layout.addWidget(self.path_button)

        v_layout.addLayout(path_layout)

        if rebuild:
            buttons = (QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
            self.buttonBox = QDialogButtonBox(buttons)
            self.buttonBox.accepted.connect(self.accept)
            self.buttonBox.rejected.connect(self.reject)
            v_layout.addWidget(self.buttonBox)
            self.setLayout(v_layout)
            return


        resource_layout = QHBoxLayout()

        resource_text = QLabel("Path to Resources: ")
        resource_layout.addWidget(resource_text)

        self.resource_line = QLineEdit()
       
        resource_layout.addWidget(self.resource_line)

        self.resource_button = QPushButton()
        self.resource_button.clicked.connect(self.resource_push)
        self.resource_button.setText("Browse...")
        resource_layout.addWidget(self.resource_button)

        v_layout.addLayout(resource_layout)

    
        extra_bins_layout = QHBoxLayout()
        
        extra_bins_text = QLabel("Path to extra binaries: ")
        extra_bins_layout.addWidget(extra_bins_text)

        self.extra_bins_line = QLineEdit()
        
        extra_bins_layout.addWidget(self.extra_bins_line)

        self.extra_bins_button = QPushButton()
        self.extra_bins_button.clicked.connect(self.extra_bins_push)
        self.extra_bins_button.setText("Browse...")
        extra_bins_layout.addWidget(self.extra_bins_button)

        v_layout.addLayout(extra_bins_layout)
    

        buttons = (QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel)
        self.buttonBox = QDialogButtonBox(buttons)
        self.buttonBox.accepted.connect(self.accept)
        self.buttonBox.rejected.connect(self.reject)
        v_layout.addWidget(self.buttonBox)
        self.setLayout(v_layout)
        pass

    def path_push(self):
        path_to = QFileDialog(self).getExistingDirectory()

        self.path_line.setText(path_to)
        pass

    def resource_push(self):
            res_to = QFileDialog(self).getExistingDirectory()

            self.resource_line.setText(res_to)
            pass
    
    def extra_bins_push(self):
        bins_to = QFileDialog(self).getOpenFileNames()
        self.bins = bins_to[0]
        self.extra_bins_line.setText(", ".join(bins_to[0]))
    
    def get_output(self, rebuild = False):
        formatted_bins = []
        for bin in self.bins:
            formatted_bins.append(
                (bin, "bin")
            )
        
        if rebuild:
            return self.path_line.text()
        
        return self.path_line.text(), self.resource_line.text(), formatted_bins