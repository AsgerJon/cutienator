//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/qtiltsensor.h, Qt 6.12.0. Changes made here are lost, save
//  CuteQTiltFilter, ritual_ZN11QTiltFilterC1Ev and ritual_take_QTiltFilter,
//  written by hand on 2026-12-12 and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <QtSensors/qtiltsensor.h>
#include <QtCore/qmetatype.h>
#include <cstring>

//  A QTiltFilter that Python can take functions over in. Every QTiltFilter
//  Python makes is one. Each function below asks the Python function handed
//  over for it, and runs Qt's own without one. Written by hand on
//  2026-12-12, as RitualGenerator wrote no Cute++ class for QTiltFilter; see
//  bin/dev_tooling/by_hand.txt. Qt's own 'filter(QSensorReading *)',
//  private, hands each reading on to 'filter(QTiltReading *)', which takes
//  the Python function; so 'take' says yes to the key of QSensorFilter's
//  'filter' as well, and keeps nothing for it.
typedef bool (*CuteQTiltFilterCall0)(const void *, QTiltReading *, int *);
typedef void (*CuteQTiltFilterCall1)(const void *, QSensor *, int *);
class CuteQTiltFilter : public QTiltFilter {
public:
  using QTiltFilter::QTiltFilter;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN11QTiltFilter6filterEP12QTiltReading")) {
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

  //  bool QTiltFilter::filter(QTiltReading *reading)
  bool filter(QTiltReading *reading) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQTiltFilterCall0 cuteCall =
          reinterpret_cast<CuteQTiltFilterCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, reading, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  void QSensorFilter::setSensor(QSensor *sensor)
  void setSensor(QSensor *sensor) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQTiltFilterCall1 cuteCall =
          reinterpret_cast<CuteQTiltFilterCall1>(taken[1]);
      cuteCall(this, sensor, &cuteHandled);
      if (cuteHandled) return;
    }
    QSensorFilter::setSensor(sensor);
  }
};

//  bool QTiltFilter::filter(QTiltReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QTiltFilter6filterEP12QTiltReading(
    QTiltFilter *self,
    QTiltReading *reading) {
  return self->filter(reading);
}

//  bool QTiltFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QTiltFilter6filterEP14QSensorReading(
    QTiltFilter *self,
    QSensorReading *reading) {
  return static_cast<QSensorFilter *>(self)->filter(reading);
}

//  QTiltFilter::QTiltFilter(), the constructor the compiler writes itself;
//  written by hand on 2026-12-12: every QTiltFilter Python makes is a
//  CuteQTiltFilter
extern "C" Q_DECL_EXPORT
QTiltFilter *ritual_ZN11QTiltFilterC1Ev() {
  return new CuteQTiltFilter();
}

//  a Python function taken by a CuteQTiltFilter, for the function named by
//  the key; written by hand on 2026-12-12
extern "C" Q_DECL_EXPORT
bool ritual_take_QTiltFilter(
    QTiltFilter *self,
    const char *key,
    void *call) {
  return static_cast<CuteQTiltFilter *>(self)->take(key, call);
}

//  the QMetaType of QTiltFilter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTiltFilter() {
  return new QMetaType(QMetaType::fromType<QTiltFilter>());
}
