//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/qorientationsensor.h, Qt 6.12.0. Changes made here are lost,
//  save CuteQOrientationFilter, ritual_ZN18QOrientationFilterC1Ev and
//  ritual_take_QOrientationFilter, written by hand on 2026-12-12 and kept by
//  hand; see bin/dev_tooling/by_hand.txt.
#include <QtSensors/qorientationsensor.h>
#include <QtCore/qmetatype.h>
#include <cstring>

//  A QOrientationFilter that Python can take functions over in. Every
//  QOrientationFilter Python makes is one. Each function below asks the
//  Python function handed over for it, and runs Qt's own without one.
//  Written by hand on 2026-12-12, as RitualGenerator wrote no Cute++ class
//  for QOrientationFilter; see bin/dev_tooling/by_hand.txt. Qt's own
//  'filter(QSensorReading *)', private, hands each reading on to
//  'filter(QOrientationReading *)', which takes the Python function; so
//  'take' says yes to the key of QSensorFilter's 'filter' as well, and keeps
//  nothing for it.
typedef bool (*CuteQOrientationFilterCall0)(
    const void *, QOrientationReading *, int *);
typedef void (*CuteQOrientationFilterCall1)(const void *, QSensor *, int *);
class CuteQOrientationFilter : public QOrientationFilter {
public:
  using QOrientationFilter::QOrientationFilter;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(
            key,
            "_ZN18QOrientationFilter6filterEP19QOrientationReading")) {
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

  //  bool QOrientationFilter::filter(QOrientationReading *reading)
  bool filter(QOrientationReading *reading) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQOrientationFilterCall0 cuteCall =
          reinterpret_cast<CuteQOrientationFilterCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, reading, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  void QSensorFilter::setSensor(QSensor *sensor)
  void setSensor(QSensor *sensor) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQOrientationFilterCall1 cuteCall =
          reinterpret_cast<CuteQOrientationFilterCall1>(taken[1]);
      cuteCall(this, sensor, &cuteHandled);
      if (cuteHandled) return;
    }
    QSensorFilter::setSensor(sensor);
  }
};

//  bool QOrientationFilter::filter(QOrientationReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QOrientationFilter6filterEP19QOrientationReading(
    QOrientationFilter *self,
    QOrientationReading *reading) {
  return self->filter(reading);
}

//  bool QOrientationFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QOrientationFilter6filterEP14QSensorReading(
    QOrientationFilter *self,
    QSensorReading *reading) {
  return static_cast<QSensorFilter *>(self)->filter(reading);
}

//  QOrientationFilter::QOrientationFilter(), the constructor the compiler
//  writes itself; written by hand on 2026-12-12: every QOrientationFilter
//  Python makes is a CuteQOrientationFilter
extern "C" Q_DECL_EXPORT
QOrientationFilter *ritual_ZN18QOrientationFilterC1Ev() {
  return new CuteQOrientationFilter();
}

//  a Python function taken by a CuteQOrientationFilter, for the function
//  named by the key; written by hand on 2026-12-12
extern "C" Q_DECL_EXPORT
bool ritual_take_QOrientationFilter(
    QOrientationFilter *self,
    const char *key,
    void *call) {
  return static_cast<CuteQOrientationFilter *>(self)->take(key, call);
}

//  the QMetaType of QOrientationFilter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOrientationFilter() {
  return new QMetaType(QMetaType::fromType<QOrientationFilter>());
}
