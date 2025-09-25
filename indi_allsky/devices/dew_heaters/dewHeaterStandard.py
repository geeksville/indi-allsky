import time
import logging

from .dewHeaterBase import DewHeaterBase


logger = logging.getLogger('indi_allsky')


class DewHeaterStandard(DewHeaterBase):

    def __init__(self, *args, **kwargs):
        super(DewHeaterStandard, self).__init__(*args, **kwargs)

        pin_1_name = kwargs['pin_1_name']
        invert_output = kwargs['invert_output']

        import board
        import digitalio

        logger.info('Initializing standard DEW HEATER device')

        pin1 = getattr(board, pin_1_name)

        self.pin = digitalio.DigitalInOut(pin1)

        # FIXME old code clean this up before sending in PR -geeksville
        #self.pin.direction = digitalio.Direction.OUTPUT
        # old code always used PUSH_PULL but instead we should give the option of open-drain
        # oops rasberry pi doesn't implement open drain
        # drive_mode = digitalio.DriveMode.OPEN_DRAIN
        # self.pin.switch_to_output(drive_mode=drive_mode)

        if invert_output:
            logger.warning('Dew heater logic reversed')
        self.invert_output = invert_output

        self._state = -1

        time.sleep(1.0)


    @property
    def state(self):
        return self._state


    @state.setter
    def state(self, new_state):
        # any positive value is ON
        new_state_b = bool(new_state)

        if new_state_b:
            logger.warning('Set dew heater state: 100%')
            self._state = 100
        else:
            logger.warning('Set dew heater state: 0%')
            self._state = 0

        if self.invert_output:
            new_state_b = not new_state_b

        if new_state_b:
            self.pin.switch_to_output(value=False)
        else:
            self.pin.switch_to_input()

    def disable(self):
        self.state = 0


    def deinit(self):
        super(DewHeaterStandard, self).deinit()
        self.pin.deinit()

