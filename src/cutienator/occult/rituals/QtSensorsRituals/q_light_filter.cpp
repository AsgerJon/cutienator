//  Written by dev_tooling.RitualGenerator from the records of
//  QtSensors/qlightsensor.h, Qt 6.12.0. Changes made here are lost, save
//  CuteQLightFilter, ritual_ZN12QLightFilterC1Ev and
//  ritual_take_QLightFilter, written by hand on 2026-12-12 and kept by hand;
//  see bin/dev_tooling/by_hand.txt.
#include <QtSensors/qlightsensor.h>
#include <QtCore/qmetatype.h>
#include <cstring>

//  A QLightFilter that Python can take functions over in. Every QLightFilter
//  Python makes is one. Each function below asks the Python function handed
//  over for it, and runs Qt's own without one. Written by hand on
//  2026-12-12, as RitualGenerator wrote no Cute++ class for QLightFilter;
//  see bin/dev_tooling/by_hand.txt. Qt's own 'filter(QSensorReading *)',
//  private, hands each reading on to 'filter(QLightReading *)', which takes
//  the Python function; so 'take' says yes to the key of QSensorFilter's
//  'filter' as well, and keeps nothing for it.
typedef bool (*CuteQLightFilterCall0)(const void *, QLightReading *, int *);
typedef void (*CuteQLightFilterCall1)(const void *, QSensor *, int *);
class CuteQLightFilter : public QLightFilter {
public:
  using QLightFilter::QLightFilter;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN12QLightFilter6filterEP13QLightReading")) {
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

  //  bool QLightFilter::filter(QLightReading *reading)
  bool filter(QLightReading *reading) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQLightFilterCall0 cuteCall =
          reinterpret_cast<CuteQLightFilterCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, reading, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return bool();
  }

  //  void QSensorFilter::setSensor(QSensor *sensor)
  void setSensor(QSensor *sensor) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQLightFilterCall1 cuteCall =
          reinterpret_cast<CuteQLightFilterCall1>(taken[1]);
      cuteCall(this, sensor, &cuteHandled);
      if (cuteHandled) return;
    }
    QSensorFilter::setSensor(sensor);
  }
};

//  bool QLightFilter::filter(QLightReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QLightFilter6filterEP13QLightReading(
    QLightFilter *self,
    QLightReading *reading) {
  return self->filter(reading);
}

//  bool QLightFilter::filter(QSensorReading *reading)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QLightFilter6filterEP14QSensorReading(
    QLightFilter *self,
    QSensorReading *reading) {
  return static_cast<QSensorFilter *>(self)->filter(reading);
}

//  QLightFilter::QLightFilter(), the constructor the compiler writes itself;
//  written by hand on 2026-12-12: every QLightFilter Python makes is a
//  CuteQLightFilter
extern "C" Q_DECL_EXPORT
QLightFilter *ritual_ZN12QLightFilterC1Ev() {
  return new CuteQLightFilter();
}

//  a Python function taken by a CuteQLightFilter, for the function named by
//  the key; written by hand on 2026-12-12
extern "C" Q_DECL_EXPORT
bool ritual_take_QLightFilter(
    QLightFilter *self,
    const char *key,
    void *call) {
  return static_cast<CuteQLightFilter *>(self)->take(key, call);
}

//  the QMetaType of QLightFilter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLightFilter() {
  return new QMetaType(QMetaType::fromType<QLightFilter>());
}
