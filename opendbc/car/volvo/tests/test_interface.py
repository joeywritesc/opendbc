import unittest

from opendbc.car.volvo.interface import CarInterface
from opendbc.car.volvo.values import CAR


class TestVolvoInterface(unittest.TestCase):
  def test_steer_actuator_delay(self):
    # lagd falls back to steerActuatorDelay + 0.2 until it learns (only above 50 mph).
    # Polestar 2 measured and learned ~0.29 s total, so 0.1 here.
    expected = {CAR.POLESTAR_2: 0.1, CAR.VOLVO_XC40_RECHARGE: 0.3, CAR.VOLVO_S60_RECHARGE: 0.3}
    for car, delay in expected.items():
      with self.subTest(car=car):
        CP = CarInterface.get_non_essential_params(car)
        self.assertAlmostEqual(CP.steerActuatorDelay, delay)


if __name__ == "__main__":
  unittest.main()
