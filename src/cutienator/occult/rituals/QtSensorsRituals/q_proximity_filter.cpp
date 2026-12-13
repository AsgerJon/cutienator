//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/qproximitysensor.h, Qt 6.12.0. Changes made here are lost, save
//  CuteQProximityFilter, ritual_ZN16QProximityFilterC1Ev and
//  ritual_take_QProximityFilter, written by hand on 2026-12-12 and kept by
//  hand; see bin/dev_tooling/by_hand.txt.
#include <QtSensors/qproximitysensor.h>
#include <QtCore/qmetatype.h>
#include <cstring>

//  A QProximityFilter that Python can take functions over in. Every
//  QProximityFilter Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one. Written by
//  hand on 2026-12-12, as RitualGenerator wrote no Cute++ class for
//  QProximityFilter; see bin/dev_tooling/by_hand.txt. Qt's own
//  'filter(QSensorReading *)', private, hands each reading on to
//  'filter(QProximityReading *)', which takes the Python function; so 'take'
//  says yes to the key of QSensorFilter's 'filter' as well, and keeps
//  nothing for it.
typedef bool (*CuteQProximityFilterCall0)(
    const void *, QProximityReading *, int *);
typedef void (*CuteQProximityFilterCall1)(const void *, QSensor *, int *);
class CuteQProximityFilter : public QProximityFilter {
public:
  using QProximityFilter::QProximityFilter;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(
            key,
            "_ZN16QProximityFilter6filterEP17QProximityReading")) {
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

  //  bool QProximityFilter::filter(QProximityReading *reading)
  bool filter(QProximityReading *reading) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQProximityFilterCall0 cuteCall =
          reinterpret_cast<CuteQProximityFilterCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, reading, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  void QSensorFilter::setSensor(QSensor *sensor)
  void setSensor(QSensor *sensor) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQProximityFilterCall1 cuteCall =
          reinterpret_cast<CuteQProximityFilterCall1>(taken[1]);
      cuteCall(this, sensor, &cuteHandled);
      if (cuteHandled) return;
    }
    QSensorFilter::setSensor(sensor);
  }
};

//  bool QProximityFilter::filter(QProximityReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QProximityFilter6filterEP17QProximityReading(
    QProximityFilter *self,
    QProximityReading *reading) {
  return self->filter(reading);
}

//  bool QProximityFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QProximityFilter6filterEP14QSensorReading(
    QProximityFilter *self,
    QSensorReading *reading) {
  return static_cast<QSensorFilter *>(self)->filter(reading);
}

//  QProximityFilter::QProximityFilter(), the constructor the compiler writes
//  itself; written by hand on 2026-12-12: every QProximityFilter Python
//  makes is a CuteQProximityFilter
extern "C" Q_DECL_EXPORT
QProximityFilter *ritual_ZN16QProximityFilterC1Ev() {
  return new CuteQProximityFilter();
}

//  a Python function taken by a CuteQProximityFilter, for the function named
//  by the key; written by hand on 2026-12-12
extern "C" Q_DECL_EXPORT
bool ritual_take_QProximityFilter(
    QProximityFilter *self,
    const char *key,
    void *call) {
  return static_cast<CuteQProximityFilter *>(self)->take(key, call);
}

//  the QMetaType of QProximityFilter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QProximityFilter() {
  return new QMetaType(QMetaType::fromType<QProximityFilter>());
}
