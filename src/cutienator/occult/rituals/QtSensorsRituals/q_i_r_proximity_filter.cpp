//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/qirproximitysensor.h, Qt 6.12.0. Changes made here are lost,
//  save CuteQIRProximityFilter, ritual_ZN18QIRProximityFilterC1Ev and
//  ritual_take_QIRProximityFilter, written by hand on 2026-12-12 and kept by
//  hand; see bin/dev_tooling/by_hand.txt.
#include <QtSensors/qirproximitysensor.h>
#include <QtCore/qmetatype.h>
#include <cstring>

//  A QIRProximityFilter that Python can take functions over in. Every
//  QIRProximityFilter Python makes is one. Each function below asks the
//  Python function handed over for it, and runs Qt's own without one.
//  Written by hand on 2026-12-12, as RitualGenerator wrote no Cute++ class
//  for QIRProximityFilter; see bin/dev_tooling/by_hand.txt. Qt's own
//  'filter(QSensorReading *)', private, hands each reading on to
//  'filter(QIRProximityReading *)', which takes the Python function; so
//  'take' says yes to the key of QSensorFilter's 'filter' as well, and keeps
//  nothing for it.
typedef bool (*CuteQIRProximityFilterCall0)(
    const void *, QIRProximityReading *, int *);
typedef void (*CuteQIRProximityFilterCall1)(const void *, QSensor *, int *);
class CuteQIRProximityFilter : public QIRProximityFilter {
public:
  using QIRProximityFilter::QIRProximityFilter;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(
            key,
            "_ZN18QIRProximityFilter6filterEP19QIRProximityReading")) {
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

  //  bool QIRProximityFilter::filter(QIRProximityReading *reading)
  bool filter(QIRProximityReading *reading) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQIRProximityFilterCall0 cuteCall =
          reinterpret_cast<CuteQIRProximityFilterCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, reading, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  void QSensorFilter::setSensor(QSensor *sensor)
  void setSensor(QSensor *sensor) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQIRProximityFilterCall1 cuteCall =
          reinterpret_cast<CuteQIRProximityFilterCall1>(taken[1]);
      cuteCall(this, sensor, &cuteHandled);
      if (cuteHandled) return;
    }
    QSensorFilter::setSensor(sensor);
  }
};

//  bool QIRProximityFilter::filter(QIRProximityReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QIRProximityFilter6filterEP19QIRProximityReading(
    QIRProximityFilter *self,
    QIRProximityReading *reading) {
  return self->filter(reading);
}

//  bool QIRProximityFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QIRProximityFilter6filterEP14QSensorReading(
    QIRProximityFilter *self,
    QSensorReading *reading) {
  return static_cast<QSensorFilter *>(self)->filter(reading);
}

//  QIRProximityFilter::QIRProximityFilter(), the constructor the compiler
//  writes itself; written by hand on 2026-12-12: every QIRProximityFilter
//  Python makes is a CuteQIRProximityFilter
extern "C" Q_DECL_EXPORT
QIRProximityFilter *ritual_ZN18QIRProximityFilterC1Ev() {
  return new CuteQIRProximityFilter();
}

//  a Python function taken by a CuteQIRProximityFilter, for the function
//  named by the key; written by hand on 2026-12-12
extern "C" Q_DECL_EXPORT
bool ritual_take_QIRProximityFilter(
    QIRProximityFilter *self,
    const char *key,
    void *call) {
  return static_cast<CuteQIRProximityFilter *>(self)->take(key, call);
}

//  the QMetaType of QIRProximityFilter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QIRProximityFilter() {
  return new QMetaType(QMetaType::fromType<QIRProximityFilter>());
}
