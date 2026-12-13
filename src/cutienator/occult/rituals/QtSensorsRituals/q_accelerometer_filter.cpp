//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/qaccelerometer.h, Qt 6.12.0. Changes made here are lost, save
//  CuteQAccelerometerFilter, ritual_ZN20QAccelerometerFilterC1Ev and
//  ritual_take_QAccelerometerFilter, written by hand on 2026-12-12 and kept
//  by hand; see bin/dev_tooling/by_hand.txt.
#include <QtSensors/qaccelerometer.h>
#include <QtCore/qmetatype.h>
#include <cstring>

//  A QAccelerometerFilter that Python can take functions over in. Every
//  QAccelerometerFilter Python makes is one. Each function below asks the
//  Python function handed over for it, and runs Qt's own without one.
//  Written by hand on 2026-12-12, as RitualGenerator wrote no Cute++ class
//  for QAccelerometerFilter; see bin/dev_tooling/by_hand.txt. Qt's own
//  'filter(QSensorReading *)', private, hands each reading on to
//  'filter(QAccelerometerReading *)', which takes the Python function; so
//  'take' says yes to the key of QSensorFilter's 'filter' as well, and keeps
//  nothing for it.
typedef bool (*CuteQAccelerometerFilterCall0)(
    const void *, QAccelerometerReading *, int *);
typedef void (*CuteQAccelerometerFilterCall1)(
    const void *, QSensor *, int *);
class CuteQAccelerometerFilter : public QAccelerometerFilter {
public:
  using QAccelerometerFilter::QAccelerometerFilter;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(
            key,
            "_ZN20QAccelerometerFilter6filterEP21QAccelerometerReading")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN13QSensorFilter9setSensorEP7QSensor")) {
      taken[1] = call;
      return true;
    }
    //  Qt's own private override hands the reading on to the
    //  function above.
    if (!std::strcmp(key, "_ZN13QSensorFilter6filterEP14QSensorReading"))
      return true;
    return false;
  }

  //  bool QAccelerometerFilter::filter(QAccelerometerReading *reading)
  bool filter(QAccelerometerReading *reading) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAccelerometerFilterCall0 cuteCall =
          reinterpret_cast<CuteQAccelerometerFilterCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, reading, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  void QSensorFilter::setSensor(QSensor *sensor)
  void setSensor(QSensor *sensor) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAccelerometerFilterCall1 cuteCall =
          reinterpret_cast<CuteQAccelerometerFilterCall1>(taken[1]);
      cuteCall(this, sensor, &cuteHandled);
      if (cuteHandled) return;
    }
    QSensorFilter::setSensor(sensor);
  }
};

//  bool QAccelerometerFilter::filter(QAccelerometerReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QAccelerometerFilter6filterEP21QAccelerometerReading(
    QAccelerometerFilter *self,
    QAccelerometerReading *reading) {
  return self->filter(reading);
}

//  bool QAccelerometerFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN20QAccelerometerFilter6filterEP14QSensorReading(
    QAccelerometerFilter *self,
    QSensorReading *reading) {
  return static_cast<QSensorFilter *>(self)->filter(reading);
}

//  QAccelerometerFilter::QAccelerometerFilter(), the constructor the
//  compiler writes itself; written by hand on 2026-12-12: every
//  QAccelerometerFilter Python makes is a CuteQAccelerometerFilter
extern "C" Q_DECL_EXPORT
QAccelerometerFilter *ritual_ZN20QAccelerometerFilterC1Ev() {
  return new CuteQAccelerometerFilter();
}

//  a Python function taken by a CuteQAccelerometerFilter, for the function
//  named by the key; written by hand on 2026-12-12
extern "C" Q_DECL_EXPORT
bool ritual_take_QAccelerometerFilter(
    QAccelerometerFilter *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAccelerometerFilter *>(self)->take(key, call);
}

//  the QMetaType of QAccelerometerFilter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccelerometerFilter() {
  return new QMetaType(QMetaType::fromType<QAccelerometerFilter>());
}
