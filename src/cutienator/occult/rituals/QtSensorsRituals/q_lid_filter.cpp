//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/qlidsensor.h, Qt 6.12.0. Changes made here are lost, save
//  CuteQLidFilter, ritual_ZN10QLidFilterC1Ev and ritual_take_QLidFilter,
//  written by hand on 2026-12-12 and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <QtSensors/qlidsensor.h>
#include <QtCore/qmetatype.h>
#include <cstring>

//  A QLidFilter that Python can take functions over in. Every QLidFilter
//  Python makes is one. Each function below asks the Python function handed
//  over for it, and runs Qt's own without one. Written by hand on
//  2026-12-12, as RitualGenerator wrote no Cute++ class for QLidFilter; see
//  bin/dev_tooling/by_hand.txt. Qt's own 'filter(QSensorReading *)',
//  private, hands each reading on to 'filter(QLidReading *)', which takes
//  the Python function; so 'take' says yes to the key of QSensorFilter's
//  'filter' as well, and keeps nothing for it.
typedef bool (*CuteQLidFilterCall0)(const void *, QLidReading *, int *);
typedef void (*CuteQLidFilterCall1)(const void *, QSensor *, int *);
class CuteQLidFilter : public QLidFilter {
public:
  using QLidFilter::QLidFilter;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN10QLidFilter6filterEP11QLidReading")) {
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

  //  bool QLidFilter::filter(QLidReading *reading)
  bool filter(QLidReading *reading) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQLidFilterCall0 cuteCall =
          reinterpret_cast<CuteQLidFilterCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, reading, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  void QSensorFilter::setSensor(QSensor *sensor)
  void setSensor(QSensor *sensor) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQLidFilterCall1 cuteCall =
          reinterpret_cast<CuteQLidFilterCall1>(taken[1]);
      cuteCall(this, sensor, &cuteHandled);
      if (cuteHandled) return;
    }
    QSensorFilter::setSensor(sensor);
  }
};

//  bool QLidFilter::filter(QLidReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QLidFilter6filterEP11QLidReading(
    QLidFilter *self,
    QLidReading *reading) {
  return self->filter(reading);
}

//  bool QLidFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN10QLidFilter6filterEP14QSensorReading(
    QLidFilter *self,
    QSensorReading *reading) {
  return static_cast<QSensorFilter *>(self)->filter(reading);
}

//  QLidFilter::QLidFilter(), the constructor the compiler writes itself;
//  written by hand on 2026-12-12: every QLidFilter Python makes is a
//  CuteQLidFilter
extern "C" Q_DECL_EXPORT
QLidFilter *ritual_ZN10QLidFilterC1Ev() {
  return new CuteQLidFilter();
}

//  a Python function taken by a CuteQLidFilter, for the function named by
//  the key; written by hand on 2026-12-12
extern "C" Q_DECL_EXPORT
bool ritual_take_QLidFilter(
    QLidFilter *self,
    const char *key,
    void *call) {
  return static_cast<CuteQLidFilter *>(self)->take(key, call);
}

//  the QMetaType of QLidFilter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLidFilter() {
  return new QMetaType(QMetaType::fromType<QLidFilter>());
}
