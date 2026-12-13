//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/qmagnetometer.h, Qt 6.12.0. Changes made here are lost, save
//  CuteQMagnetometerFilter, ritual_ZN19QMagnetometerFilterC1Ev and
//  ritual_take_QMagnetometerFilter, written by hand on 2026-12-12 and kept
//  by hand; see bin/dev_tooling/by_hand.txt.
#include <QtSensors/qmagnetometer.h>
#include <QtCore/qmetatype.h>
#include <cstring>

//  A QMagnetometerFilter that Python can take functions over in. Every
//  QMagnetometerFilter Python makes is one. Each function below asks the
//  Python function handed over for it, and runs Qt's own without one.
//  Written by hand on 2026-12-12, as RitualGenerator wrote no Cute++ class
//  for QMagnetometerFilter; see bin/dev_tooling/by_hand.txt. Qt's own
//  'filter(QSensorReading *)', private, hands each reading on to
//  'filter(QMagnetometerReading *)', which takes the Python function; so
//  'take' says yes to the key of QSensorFilter's 'filter' as well, and keeps
//  nothing for it.
typedef bool (*CuteQMagnetometerFilterCall0)(
    const void *, QMagnetometerReading *, int *);
typedef void (*CuteQMagnetometerFilterCall1)(const void *, QSensor *, int *);
class CuteQMagnetometerFilter : public QMagnetometerFilter {
public:
  using QMagnetometerFilter::QMagnetometerFilter;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(
            key,
            "_ZN19QMagnetometerFilter6filterEP20QMagnetometerReading")) {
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

  //  bool QMagnetometerFilter::filter(QMagnetometerReading *reading)
  bool filter(QMagnetometerReading *reading) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQMagnetometerFilterCall0 cuteCall =
          reinterpret_cast<CuteQMagnetometerFilterCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, reading, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  void QSensorFilter::setSensor(QSensor *sensor)
  void setSensor(QSensor *sensor) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQMagnetometerFilterCall1 cuteCall =
          reinterpret_cast<CuteQMagnetometerFilterCall1>(taken[1]);
      cuteCall(this, sensor, &cuteHandled);
      if (cuteHandled) return;
    }
    QSensorFilter::setSensor(sensor);
  }
};

//  bool QMagnetometerFilter::filter(QMagnetometerReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QMagnetometerFilter6filterEP20QMagnetometerReading(
    QMagnetometerFilter *self,
    QMagnetometerReading *reading) {
  return self->filter(reading);
}

//  bool QMagnetometerFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QMagnetometerFilter6filterEP14QSensorReading(
    QMagnetometerFilter *self,
    QSensorReading *reading) {
  return static_cast<QSensorFilter *>(self)->filter(reading);
}

//  QMagnetometerFilter::QMagnetometerFilter(), the constructor the compiler
//  writes itself; written by hand on 2026-12-12: every QMagnetometerFilter
//  Python makes is a CuteQMagnetometerFilter
extern "C" Q_DECL_EXPORT
QMagnetometerFilter *ritual_ZN19QMagnetometerFilterC1Ev() {
  return new CuteQMagnetometerFilter();
}

//  a Python function taken by a CuteQMagnetometerFilter, for the function
//  named by the key; written by hand on 2026-12-12
extern "C" Q_DECL_EXPORT
bool ritual_take_QMagnetometerFilter(
    QMagnetometerFilter *self,
    const char *key,
    void *call) {
  return static_cast<CuteQMagnetometerFilter *>(self)->take(key, call);
}

//  the QMetaType of QMagnetometerFilter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMagnetometerFilter() {
  return new QMetaType(QMetaType::fromType<QMagnetometerFilter>());
}
