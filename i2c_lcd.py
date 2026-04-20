from lcd_api import LcdApi
from time import sleep_ms

class I2cLcd(LcdApi):

    BACKLIGHT = 0x08  # Backlight bit

    def __init__(self, i2c, i2c_addr, num_lines, num_columns):
        self.i2c = i2c
        self.i2c_addr = i2c_addr

        sleep_ms(20)

        self._write(0x30)
        sleep_ms(5)
        self._write(0x30)
        sleep_ms(1)
        self._write(0x30)
        self._write(0x20)

        super().__init__(num_lines, num_columns)

    def _write(self, data):
        self.i2c.writeto(self.i2c_addr, bytes([data | self.BACKLIGHT]))

    def hal_write_command(self, cmd):
        self._send(cmd, 0)

    def hal_write_data(self, data):
        self._send(data, 1)

    def _send(self, data, mode):
        high = (data & 0xF0) | mode
        low = ((data << 4) & 0xF0) | mode

        self._write(high | 0x04)
        self._write(high)

        self._write(low | 0x04)
        self._write(low)