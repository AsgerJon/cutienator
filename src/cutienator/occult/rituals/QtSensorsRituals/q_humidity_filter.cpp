//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/qhumiditysensor.h, Qt 6.12.0. Changes made here are lost, save
//  CuteQHumidityFilter, ritual_ZN15QHumidityFilterC1Ev and
//  ritual_take_QHumidityFilter, written by hand on 2026-12-12 and kept by
//  hand; see bin/dev_tooling/by_hand.txt.
#include <QtSensors/qhumiditysensor.h>
#include <QtCore/qmetatype.h>
#include <cstring>

//  A QHumidityFilter that Python can take functions over in. Every
//  QHumidityFilter Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one. Written by
//  hand on 2026-12-12, as RitualGenerator wrote no Cute++ class for
//  QHumidityFilter; see bin/dev_tooling/by_hand.txt. Qt's own
//  'filter(QSensorReading *)', private, hands each reading on to
//  'filter(QHumidityReading *)', which takes the Python function; so 'take'
//  says yes to the key of QSensorFilter's 'filter' as well, and keeps
//  nothing for it.
typedef bool (*CuteQHumidityFilterCall0)(
    const void *, QHumidityReading *, int *);
typedef void (*CuteQHumidityFilterCall1)(const void *, QSensor *, int *);
class CuteQHumidityFilter : public QHumidityFilter {
public:
  using QHumidityFilter::QHumidityFilter;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(
            key,
            "_ZN15QHumidityFilter6filterEP16QHumidityReading")) {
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

  //  bool QHumidityFilter::filter(QHumidityReading *reading)
  bool filter(QHumidityReading *reading) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQHumidityFilterCall0 cuteCall =
          reinterpret_cast<CuteQHumidityFilterCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, reading, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  void QSensorFilter::setSensor(QSensor *sensor)
  void setSensor(QSensor *sensor) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQHumidityFilterCall1 cuteCall =
          reinterpret_cast<CuteQHumidityFilterCall1>(taken[1]);
      cuteCall(this, sensor, &cuteHandled);
      if (cuteHandled) return;
    }
    QSensorFilter::setSensor(sensor);
  }
};

//  bool QHumidityFilter::filter(QHumidityReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QHumidityFilter6filterEP16QHumidityReading(
    QHumidityFilter *self,
    QHumidityReading *reading) {
  return self->filter(reading);
}

//  bool QHumidityFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QHumidityFilter6filterEP14QSensorReading(
    QHumidityFilter *self,
    QSensorReading *reading) {
  return static_cast<QSensorFilter *>(self)->filter(reading);
}

//  QHumidityFilter::QHumidityFilter(), the constructor the compiler writes
//  itself; written by hand on 2026-12-12: every QHumidityFilter Python makes
//  is a CuteQHumidityFilter
extern "C" Q_DECL_EXPORT
QHumidityFilter *ritual_ZN15QHumidityFilterC1Ev() {
  return new CuteQHumidityFilter();
}

//  a Python function taken by a CuteQHumidityFilter, for the function named
//  by the key; written by hand on 2026-12-12
extern "C" Q_DECL_EXPORT
bool ritual_take_QHumidityFilter(
    QHumidityFilter *self,
    const char *key,
    void *call) {
  return static_cast<CuteQHumidityFilter *>(self)->take(key, call);
}

//  the QMetaType of QHumidityFilter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHumidityFilter() {
  return new QMetaType(QMetaType::fromType<QHumidityFilter>());
}
