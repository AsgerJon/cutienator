//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/qpressuresensor.h, Qt 6.12.0. Changes made here are lost, save
//  CuteQPressureFilter, ritual_ZN15QPressureFilterC1Ev and
//  ritual_take_QPressureFilter, written by hand on 2026-12-12 and kept by
//  hand; see bin/dev_tooling/by_hand.txt.
#include <QtSensors/qpressuresensor.h>
#include <QtCore/qmetatype.h>
#include <cstring>

//  A QPressureFilter that Python can take functions over in. Every
//  QPressureFilter Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one. Written by
//  hand on 2026-12-12, as RitualGenerator wrote no Cute++ class for
//  QPressureFilter; see bin/dev_tooling/by_hand.txt. Qt's own
//  'filter(QSensorReading *)', private, hands each reading on to
//  'filter(QPressureReading *)', which takes the Python function; so 'take'
//  says yes to the key of QSensorFilter's 'filter' as well, and keeps
//  nothing for it.
typedef bool (*CuteQPressureFilterCall0)(
    const void *, QPressureReading *, int *);
typedef void (*CuteQPressureFilterCall1)(const void *, QSensor *, int *);
class CuteQPressureFilter : public QPressureFilter {
public:
  using QPressureFilter::QPressureFilter;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(
            key,
            "_ZN15QPressureFilter6filterEP16QPressureReading")) {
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

  //  bool QPressureFilter::filter(QPressureReading *reading)
  bool filter(QPressureReading *reading) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQPressureFilterCall0 cuteCall =
          reinterpret_cast<CuteQPressureFilterCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, reading, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  void QSensorFilter::setSensor(QSensor *sensor)
  void setSensor(QSensor *sensor) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQPressureFilterCall1 cuteCall =
          reinterpret_cast<CuteQPressureFilterCall1>(taken[1]);
      cuteCall(this, sensor, &cuteHandled);
      if (cuteHandled) return;
    }
    QSensorFilter::setSensor(sensor);
  }
};

//  bool QPressureFilter::filter(QPressureReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QPressureFilter6filterEP16QPressureReading(
    QPressureFilter *self,
    QPressureReading *reading) {
  return self->filter(reading);
}

//  bool QPressureFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QPressureFilter6filterEP14QSensorReading(
    QPressureFilter *self,
    QSensorReading *reading) {
  return static_cast<QSensorFilter *>(self)->filter(reading);
}

//  QPressureFilter::QPressureFilter(), the constructor the compiler writes
//  itself; written by hand on 2026-12-12: every QPressureFilter Python makes
//  is a CuteQPressureFilter
extern "C" Q_DECL_EXPORT
QPressureFilter *ritual_ZN15QPressureFilterC1Ev() {
  return new CuteQPressureFilter();
}

//  a Python function taken by a CuteQPressureFilter, for the function named
//  by the key; written by hand on 2026-12-12
extern "C" Q_DECL_EXPORT
bool ritual_take_QPressureFilter(
    QPressureFilter *self,
    const char *key,
    void *call) {
  return static_cast<CuteQPressureFilter *>(self)->take(key, call);
}

//  the QMetaType of QPressureFilter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPressureFilter() {
  return new QMetaType(QMetaType::fromType<QPressureFilter>());
}
