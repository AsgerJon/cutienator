//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/qrotationsensor.h, Qt 6.12.0. Changes made here are lost, save
//  CuteQRotationFilter, ritual_ZN15QRotationFilterC1Ev and
//  ritual_take_QRotationFilter, written by hand on 2026-12-12 and kept by
//  hand; see bin/dev_tooling/by_hand.txt.
#include <QtSensors/qrotationsensor.h>
#include <QtCore/qmetatype.h>
#include <cstring>

//  A QRotationFilter that Python can take functions over in. Every
//  QRotationFilter Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one. Written by
//  hand on 2026-12-12, as RitualGenerator wrote no Cute++ class for
//  QRotationFilter; see bin/dev_tooling/by_hand.txt. Qt's own
//  'filter(QSensorReading *)', private, hands each reading on to
//  'filter(QRotationReading *)', which takes the Python function; so 'take'
//  says yes to the key of QSensorFilter's 'filter' as well, and keeps
//  nothing for it.
typedef bool (*CuteQRotationFilterCall0)(
    const void *, QRotationReading *, int *);
typedef void (*CuteQRotationFilterCall1)(const void *, QSensor *, int *);
class CuteQRotationFilter : public QRotationFilter {
public:
  using QRotationFilter::QRotationFilter;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(
            key,
            "_ZN15QRotationFilter6filterEP16QRotationReading")) {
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

  //  bool QRotationFilter::filter(QRotationReading *reading)
  bool filter(QRotationReading *reading) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQRotationFilterCall0 cuteCall =
          reinterpret_cast<CuteQRotationFilterCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, reading, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  void QSensorFilter::setSensor(QSensor *sensor)
  void setSensor(QSensor *sensor) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQRotationFilterCall1 cuteCall =
          reinterpret_cast<CuteQRotationFilterCall1>(taken[1]);
      cuteCall(this, sensor, &cuteHandled);
      if (cuteHandled) return;
    }
    QSensorFilter::setSensor(sensor);
  }
};

//  bool QRotationFilter::filter(QRotationReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QRotationFilter6filterEP16QRotationReading(
    QRotationFilter *self,
    QRotationReading *reading) {
  return self->filter(reading);
}

//  bool QRotationFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QRotationFilter6filterEP14QSensorReading(
    QRotationFilter *self,
    QSensorReading *reading) {
  return static_cast<QSensorFilter *>(self)->filter(reading);
}

//  QRotationFilter::QRotationFilter(), the constructor the compiler writes
//  itself; written by hand on 2026-12-12: every QRotationFilter Python makes
//  is a CuteQRotationFilter
extern "C" Q_DECL_EXPORT
QRotationFilter *ritual_ZN15QRotationFilterC1Ev() {
  return new CuteQRotationFilter();
}

//  a Python function taken by a CuteQRotationFilter, for the function named
//  by the key; written by hand on 2026-12-12
extern "C" Q_DECL_EXPORT
bool ritual_take_QRotationFilter(
    QRotationFilter *self,
    const char *key,
    void *call) {
  return static_cast<CuteQRotationFilter *>(self)->take(key, call);
}

//  the QMetaType of QRotationFilter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRotationFilter() {
  return new QMetaType(QMetaType::fromType<QRotationFilter>());
}
