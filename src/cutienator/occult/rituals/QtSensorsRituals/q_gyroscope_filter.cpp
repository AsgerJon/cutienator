//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/qgyroscope.h, Qt 6.12.0. Changes made here are lost, save
//  CuteQGyroscopeFilter, ritual_ZN16QGyroscopeFilterC1Ev and
//  ritual_take_QGyroscopeFilter, written by hand on 2026-12-12 and kept by
//  hand; see bin/dev_tooling/by_hand.txt.
#include <QtSensors/qgyroscope.h>
#include <QtCore/qmetatype.h>
#include <cstring>

//  A QGyroscopeFilter that Python can take functions over in. Every
//  QGyroscopeFilter Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one. Written by
//  hand on 2026-12-12, as RitualGenerator wrote no Cute++ class for
//  QGyroscopeFilter; see bin/dev_tooling/by_hand.txt. Qt's own
//  'filter(QSensorReading *)', private, hands each reading on to
//  'filter(QGyroscopeReading *)', which takes the Python function; so 'take'
//  says yes to the key of QSensorFilter's 'filter' as well, and keeps
//  nothing for it.
typedef bool (*CuteQGyroscopeFilterCall0)(
    const void *, QGyroscopeReading *, int *);
typedef void (*CuteQGyroscopeFilterCall1)(const void *, QSensor *, int *);
class CuteQGyroscopeFilter : public QGyroscopeFilter {
public:
  using QGyroscopeFilter::QGyroscopeFilter;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(
            key,
            "_ZN16QGyroscopeFilter6filterEP17QGyroscopeReading")) {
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

  //  bool QGyroscopeFilter::filter(QGyroscopeReading *reading)
  bool filter(QGyroscopeReading *reading) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQGyroscopeFilterCall0 cuteCall =
          reinterpret_cast<CuteQGyroscopeFilterCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, reading, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  void QSensorFilter::setSensor(QSensor *sensor)
  void setSensor(QSensor *sensor) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQGyroscopeFilterCall1 cuteCall =
          reinterpret_cast<CuteQGyroscopeFilterCall1>(taken[1]);
      cuteCall(this, sensor, &cuteHandled);
      if (cuteHandled) return;
    }
    QSensorFilter::setSensor(sensor);
  }
};

//  bool QGyroscopeFilter::filter(QGyroscopeReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QGyroscopeFilter6filterEP17QGyroscopeReading(
    QGyroscopeFilter *self,
    QGyroscopeReading *reading) {
  return self->filter(reading);
}

//  bool QGyroscopeFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN16QGyroscopeFilter6filterEP14QSensorReading(
    QGyroscopeFilter *self,
    QSensorReading *reading) {
  return static_cast<QSensorFilter *>(self)->filter(reading);
}

//  QGyroscopeFilter::QGyroscopeFilter(), the constructor the compiler writes
//  itself; written by hand on 2026-12-12: every QGyroscopeFilter Python
//  makes is a CuteQGyroscopeFilter
extern "C" Q_DECL_EXPORT
QGyroscopeFilter *ritual_ZN16QGyroscopeFilterC1Ev() {
  return new CuteQGyroscopeFilter();
}

//  a Python function taken by a CuteQGyroscopeFilter, for the function named
//  by the key; written by hand on 2026-12-12
extern "C" Q_DECL_EXPORT
bool ritual_take_QGyroscopeFilter(
    QGyroscopeFilter *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGyroscopeFilter *>(self)->take(key, call);
}

//  the QMetaType of QGyroscopeFilter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGyroscopeFilter() {
  return new QMetaType(QMetaType::fromType<QGyroscopeFilter>());
}
