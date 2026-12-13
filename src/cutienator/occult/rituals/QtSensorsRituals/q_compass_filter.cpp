//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/qcompass.h, Qt 6.12.0. Changes made here are lost, save
//  CuteQCompassFilter, ritual_ZN14QCompassFilterC1Ev and
//  ritual_take_QCompassFilter, written by hand on 2026-12-12 and kept by
//  hand; see bin/dev_tooling/by_hand.txt.
#include <QtSensors/qcompass.h>
#include <QtCore/qmetatype.h>
#include <cstring>

//  A QCompassFilter that Python can take functions over in. Every
//  QCompassFilter Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one. Written by
//  hand on 2026-12-12, as RitualGenerator wrote no Cute++ class for
//  QCompassFilter; see bin/dev_tooling/by_hand.txt. Qt's own
//  'filter(QSensorReading *)', private, hands each reading on to
//  'filter(QCompassReading *)', which takes the Python function; so 'take'
//  says yes to the key of QSensorFilter's 'filter' as well, and keeps
//  nothing for it.
typedef bool (*CuteQCompassFilterCall0)(
    const void *, QCompassReading *, int *);
typedef void (*CuteQCompassFilterCall1)(const void *, QSensor *, int *);
class CuteQCompassFilter : public QCompassFilter {
public:
  using QCompassFilter::QCompassFilter;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN14QCompassFilter6filterEP15QCompassReading")) {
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

  //  bool QCompassFilter::filter(QCompassReading *reading)
  bool filter(QCompassReading *reading) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQCompassFilterCall0 cuteCall =
          reinterpret_cast<CuteQCompassFilterCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, reading, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  void QSensorFilter::setSensor(QSensor *sensor)
  void setSensor(QSensor *sensor) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQCompassFilterCall1 cuteCall =
          reinterpret_cast<CuteQCompassFilterCall1>(taken[1]);
      cuteCall(this, sensor, &cuteHandled);
      if (cuteHandled) return;
    }
    QSensorFilter::setSensor(sensor);
  }
};

//  bool QCompassFilter::filter(QCompassReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QCompassFilter6filterEP15QCompassReading(
    QCompassFilter *self,
    QCompassReading *reading) {
  return self->filter(reading);
}

//  bool QCompassFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN14QCompassFilter6filterEP14QSensorReading(
    QCompassFilter *self,
    QSensorReading *reading) {
  return static_cast<QSensorFilter *>(self)->filter(reading);
}

//  QCompassFilter::QCompassFilter(), the constructor the compiler writes
//  itself; written by hand on 2026-12-12: every QCompassFilter Python makes
//  is a CuteQCompassFilter
extern "C" Q_DECL_EXPORT
QCompassFilter *ritual_ZN14QCompassFilterC1Ev() {
  return new CuteQCompassFilter();
}

//  a Python function taken by a CuteQCompassFilter, for the function named
//  by the key; written by hand on 2026-12-12
extern "C" Q_DECL_EXPORT
bool ritual_take_QCompassFilter(
    QCompassFilter *self,
    const char *key,
    void *call) {
  return static_cast<CuteQCompassFilter *>(self)->take(key, call);
}

//  the QMetaType of QCompassFilter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCompassFilter() {
  return new QMetaType(QMetaType::fromType<QCompassFilter>());
}
