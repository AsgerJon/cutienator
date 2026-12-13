"""
The 'cutienator.QtSensors' package provides the cute classes of the part
of Qt named QtSensors, under the name PySide6 has for it.

  from cutienator.QtSensors import QSensorChangesInterface

A class is brought in the first time it is asked for, with the files it
needs and no others. So bringing in the package costs nothing, and a
program pays for the classes it uses.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

__all__ = (
    'QSensorChangesInterface',
    'QSensorPluginInterface',
    'qoutputrange',
    'QSensorReading',
    'QAccelerometerReading',
    'QAmbientLightReading',
    'QAmbientTemperatureReading',
    'QCompassReading',
    'QGyroscopeReading',
    'QHumidityReading',
    'QIRProximityReading',
    'QLidReading',
    'QLightReading',
    'QMagnetometerReading',
    'QOrientationReading',
    'QPressureReading',
    'QProximityReading',
    'QRotationReading',
    'QSensor',
    'QSensorFilter',
    'QTapReading',
    'QTiltReading',
    'QAccelerometer',
    'QAccelerometerFilter',
    'QAmbientLightFilter',
    'QAmbientLightSensor',
    'QAmbientTemperatureFilter',
    'QAmbientTemperatureSensor',
    'QCompass',
    'QCompassFilter',
    'QGyroscope',
    'QGyroscopeFilter',
    'QHumidityFilter',
    'QHumiditySensor',
    'QIRProximityFilter',
    'QIRProximitySensor',
    'QLidFilter',
    'QLidSensor',
    'QLightFilter',
    'QLightSensor',
    'QMagnetometer',
    'QMagnetometerFilter',
    'QOrientationFilter',
    'QOrientationSensor',
    'QPressureFilter',
    'QPressureSensor',
    'QProximityFilter',
    'QProximitySensor',
    'QRotationFilter',
    'QRotationSensor',
    'QSensorBackend',
    'QSensorBackendFactory',
    'QTapFilter',
    'QTapSensor',
    'QTiltFilter',
    'QTiltSensor',
    'QSensorManager',
    'qoutputrangelist',
    'QFilterList',
)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List

  from ._q_sensor_changes_interface import QSensorChangesInterface
  from ._q_sensor_plugin_interface import QSensorPluginInterface
  from ._qoutputrange import qoutputrange
  from ._q_sensor_reading import QSensorReading
  from ._q_accelerometer_reading import QAccelerometerReading
  from ._q_ambient_light_reading import QAmbientLightReading
  from ._q_ambient_temperature_reading import QAmbientTemperatureReading
  from ._q_compass_reading import QCompassReading
  from ._q_gyroscope_reading import QGyroscopeReading
  from ._q_humidity_reading import QHumidityReading
  from ._q_i_r_proximity_reading import QIRProximityReading
  from ._q_lid_reading import QLidReading
  from ._q_light_reading import QLightReading
  from ._q_magnetometer_reading import QMagnetometerReading
  from ._q_orientation_reading import QOrientationReading
  from ._q_pressure_reading import QPressureReading
  from ._q_proximity_reading import QProximityReading
  from ._q_rotation_reading import QRotationReading
  from ._q_sensor import QSensor
  from ._q_sensor_filter import QSensorFilter
  from ._q_tap_reading import QTapReading
  from ._q_tilt_reading import QTiltReading
  from ._q_accelerometer import QAccelerometer
  from ._q_accelerometer_filter import QAccelerometerFilter
  from ._q_ambient_light_filter import QAmbientLightFilter
  from ._q_ambient_light_sensor import QAmbientLightSensor
  from ._q_ambient_temperature_filter import QAmbientTemperatureFilter
  from ._q_ambient_temperature_sensor import QAmbientTemperatureSensor
  from ._q_compass import QCompass
  from ._q_compass_filter import QCompassFilter
  from ._q_gyroscope import QGyroscope
  from ._q_gyroscope_filter import QGyroscopeFilter
  from ._q_humidity_filter import QHumidityFilter
  from ._q_humidity_sensor import QHumiditySensor
  from ._q_i_r_proximity_filter import QIRProximityFilter
  from ._q_i_r_proximity_sensor import QIRProximitySensor
  from ._q_lid_filter import QLidFilter
  from ._q_lid_sensor import QLidSensor
  from ._q_light_filter import QLightFilter
  from ._q_light_sensor import QLightSensor
  from ._q_magnetometer import QMagnetometer
  from ._q_magnetometer_filter import QMagnetometerFilter
  from ._q_orientation_filter import QOrientationFilter
  from ._q_orientation_sensor import QOrientationSensor
  from ._q_pressure_filter import QPressureFilter
  from ._q_pressure_sensor import QPressureSensor
  from ._q_proximity_filter import QProximityFilter
  from ._q_proximity_sensor import QProximitySensor
  from ._q_rotation_filter import QRotationFilter
  from ._q_rotation_sensor import QRotationSensor
  from ._q_sensor_backend import QSensorBackend
  from ._q_sensor_backend_factory import QSensorBackendFactory
  from ._q_tap_filter import QTapFilter
  from ._q_tap_sensor import QTapSensor
  from ._q_tilt_filter import QTiltFilter
  from ._q_tilt_sensor import QTiltSensor
  from ._q_sensor_manager import QSensorManager
  from ._qoutputrange import qoutputrangelist
  from ._q_sensor_filter import QFilterList
else:
  #  The namespace of Qt this package stands for, as Qt writes it; '' for a
  #  part of Qt that has no namespace of its own name.
  __qt_space__ = ''
  #  Where each class is: the file that is brought in the first time the
  #  class is asked for.
  __class_files__ = {
      'QSensorChangesInterface': '_q_sensor_changes_interface',
      'QSensorPluginInterface': '_q_sensor_plugin_interface',
      'qoutputrange': '_qoutputrange',
      'QSensorReading': '_q_sensor_reading',
      'QAccelerometerReading': '_q_accelerometer_reading',
      'QAmbientLightReading': '_q_ambient_light_reading',
      'QAmbientTemperatureReading': '_q_ambient_temperature_reading',
      'QCompassReading': '_q_compass_reading',
      'QGyroscopeReading': '_q_gyroscope_reading',
      'QHumidityReading': '_q_humidity_reading',
      'QIRProximityReading': '_q_i_r_proximity_reading',
      'QLidReading': '_q_lid_reading',
      'QLightReading': '_q_light_reading',
      'QMagnetometerReading': '_q_magnetometer_reading',
      'QOrientationReading': '_q_orientation_reading',
      'QPressureReading': '_q_pressure_reading',
      'QProximityReading': '_q_proximity_reading',
      'QRotationReading': '_q_rotation_reading',
      'QSensor': '_q_sensor',
      'QSensorFilter': '_q_sensor_filter',
      'QTapReading': '_q_tap_reading',
      'QTiltReading': '_q_tilt_reading',
      'QAccelerometer': '_q_accelerometer',
      'QAccelerometerFilter': '_q_accelerometer_filter',
      'QAmbientLightFilter': '_q_ambient_light_filter',
      'QAmbientLightSensor': '_q_ambient_light_sensor',
      'QAmbientTemperatureFilter': '_q_ambient_temperature_filter',
      'QAmbientTemperatureSensor': '_q_ambient_temperature_sensor',
      'QCompass': '_q_compass',
      'QCompassFilter': '_q_compass_filter',
      'QGyroscope': '_q_gyroscope',
      'QGyroscopeFilter': '_q_gyroscope_filter',
      'QHumidityFilter': '_q_humidity_filter',
      'QHumiditySensor': '_q_humidity_sensor',
      'QIRProximityFilter': '_q_i_r_proximity_filter',
      'QIRProximitySensor': '_q_i_r_proximity_sensor',
      'QLidFilter': '_q_lid_filter',
      'QLidSensor': '_q_lid_sensor',
      'QLightFilter': '_q_light_filter',
      'QLightSensor': '_q_light_sensor',
      'QMagnetometer': '_q_magnetometer',
      'QMagnetometerFilter': '_q_magnetometer_filter',
      'QOrientationFilter': '_q_orientation_filter',
      'QOrientationSensor': '_q_orientation_sensor',
      'QPressureFilter': '_q_pressure_filter',
      'QPressureSensor': '_q_pressure_sensor',
      'QProximityFilter': '_q_proximity_filter',
      'QProximitySensor': '_q_proximity_sensor',
      'QRotationFilter': '_q_rotation_filter',
      'QRotationSensor': '_q_rotation_sensor',
      'QSensorBackend': '_q_sensor_backend',
      'QSensorBackendFactory': '_q_sensor_backend_factory',
      'QTapFilter': '_q_tap_filter',
      'QTapSensor': '_q_tap_sensor',
      'QTiltFilter': '_q_tilt_filter',
      'QTiltSensor': '_q_tilt_sensor',
      'QSensorManager': '_q_sensor_manager',
      'qoutputrangelist': '_qoutputrange',
      'QFilterList': '_q_sensor_filter',
  }
  #  Where each enumerating class is, the same way, and each name Qt has for
  #  the combinations of one.
  __enumerating_files__ = {}
  #  The enumerating class of each member that C++ has as a name of this
  #  package itself, as 'Qt::AlignLeft' is the 'AlignLeft' of
  #  'Qt::AlignmentFlag'.
  __member_classes__ = {}
  #  The namespaces right inside this package, each a package of its own.
  __space_packages__ = ()
  #  The same namespace in the other parts of Qt that write in it: a name
  #  this package does not hold is asked of theirs.
  __also_in__ = ()
  #  The name each class of the package goes by where it is not the name of
  #  its class statement, by its file and its qualified name, as a 'WAIT'
  #  names it; see 'MetaCute.getLateName'.
  __late_names__ = {}


  def __getattr__(name: str) -> Any:
    """
    Brings in a name of this package the first time it is asked for, as by
    'from cutienator.QtSensors import QSensorChangesInterface'. Python calls
    this for a name the package does not hold yet. A class is brought in with
    its file, which brings in the files that class needs and no others. A
    namespace is a package of its own. A member of an enumerating class is
    taken from that class: C++ has it as a name of the package itself. What
    this gives is kept here for the next time.

    Raises
    ------

    AttributeError
      The package has nothing of that name.
    """
    if name in __space_packages__:
      value = importlib.import_module('.%s' % name, __name__)
    elif name in __class_files__:
      fileName = __class_files__[name]
      module = importlib.import_module('.%s' % fileName, __name__)
      value = getattr(module, name)
    elif name in __enumerating_files__:
      fileName = __enumerating_files__[name]
      module = importlib.import_module('.%s' % fileName, __name__)
      value = getattr(module, name)
    elif name in __member_classes__:
      value = getattr(__getattr__(__member_classes__[name]), name)
    else:
      #  The same namespace in another part may hold it.
      for other in __also_in__:
        space = importlib.import_module(other, __name__)
        if name in space.__dir__():
          value = getattr(space, name)
          break
      else:
        infoSpec = """module '%s' has no attribute '%s'"""
        raise AttributeError(infoSpec % (__name__, name)) from None
    globals()[name] = value
    return value


  def __dir__() -> List[str]:
    """Names everything of the package, brought in or not."""
    return [*__all__]
