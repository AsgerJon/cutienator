//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qtestsupport_widgets.h, Qt 6.12.0. Changes made here are lost,
//  save 'CuteQTest_QTouchEventWidgetSequence' and
//  'ritual_cute_touch_widget_sequence_stationary_own', written by hand on
//  2026-12-12 and kept by hand; see bin/dev_tooling/by_hand.txt.
//  The Cute++ class takes Python's 'stationary' too (taken[1]), handing
//  Qt back a reference to the sequence the Python function gave.
#include <QtWidgets/QtWidgets>
#include <QtWidgets/qtestsupport_widgets.h>
#include <QtCore/qpoint.h>
#include <cstring>

//  A QTest::QTouchEventWidgetSequence that Python can take functions over in. Every QTest::QTouchEventWidgetSequence
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQTest_QTouchEventWidgetSequenceCall0)(const void *, bool, int *);
typedef const QTest::QTouchEventWidgetSequence * (*CuteQTest_QTouchEventWidgetSequenceCall1)(const void *, int, int *);
class CuteQTest_QTouchEventWidgetSequence : public QTest::QTouchEventWidgetSequence {
public:
  using QTest::QTouchEventWidgetSequence::QTouchEventWidgetSequence;
  CuteQTest_QTouchEventWidgetSequence(const QTest::QTouchEventWidgetSequence & other) : QTest::QTouchEventWidgetSequence(other) {}
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN5QTest19QTouchEventSequence6commitEb")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN5QTest19QTouchEventSequence10stationaryEi")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

  //  QTouchEventWidgetSequence
  //      &QTest::QTouchEventWidgetSequence::stationary(int touchId)
  //  Written by hand on 2026-12-12, as CuteQTest_QTouchEventSequence of
  //  QtGui takes it: Qt takes back a reference, to the sequence itself in
  //  Qt's own and in every one built on it, of this class (Qt's override
  //  gives a QTouchEventWidgetSequence &). The Python function gives a
  //  cute QTest::QTouchEventWidgetSequence, which the class file's own
  //  '__virtual_functions__' holds it to, and Python keeps it for the
  //  call; Qt is handed a reference to that very object, no copy.
  QTest::QTouchEventWidgetSequence &stationary(int touchId) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQTest_QTouchEventWidgetSequenceCall1 cuteCall = reinterpret_cast<CuteQTest_QTouchEventWidgetSequenceCall1>(taken[1]);
      const QTest::QTouchEventWidgetSequence * cuteGiven = cuteCall(this, touchId, &cuteHandled);
      if (cuteHandled && cuteGiven) return *const_cast<QTest::QTouchEventWidgetSequence *>(cuteGiven);
    }
    return QTest::QTouchEventWidgetSequence::stationary(touchId);
  }

  //  bool QTest::QTouchEventWidgetSequence::commit(bool processEvents)
  bool commit(bool processEvents) override {
    if (taken[0]) {
      int handled = 0;
      CuteQTest_QTouchEventWidgetSequenceCall0 call = reinterpret_cast<CuteQTest_QTouchEventWidgetSequenceCall0>(taken[0]);
      bool given = call(this, processEvents, &handled);
      if (handled) return given;
    }
    return QTest::QTouchEventWidgetSequence::commit(processEvents);
  }
};

//  QTest::QTouchEventWidgetSequence::~QTouchEventWidgetSequence()
extern "C" Q_DECL_EXPORT
void ritual_ZN5QTest25QTouchEventWidgetSequenceD1Ev(
    QTest::QTouchEventWidgetSequence *self) {
  delete self;
}

//  QTouchEventWidgetSequence &QTest::QTouchEventWidgetSequence::press(int
//      touchId, const QPoint &pt, QWidget *widget)
extern "C" Q_DECL_EXPORT
QTest::QTouchEventWidgetSequence *ritual_ZN5QTest25QTouchEventWidgetSequence5pressEiRK6QPointP7QWidget(
    QTest::QTouchEventWidgetSequence *self,
    int touchId,
    const QPoint *pt,
    QWidget *widget) {
  return &(self->press(touchId, *pt, widget));
}

//  QTouchEventWidgetSequence &QTest::QTouchEventWidgetSequence::move(int
//      touchId, const QPoint &pt, QWidget *widget)
extern "C" Q_DECL_EXPORT
QTest::QTouchEventWidgetSequence *ritual_ZN5QTest25QTouchEventWidgetSequence4moveEiRK6QPointP7QWidget(
    QTest::QTouchEventWidgetSequence *self,
    int touchId,
    const QPoint *pt,
    QWidget *widget) {
  return &(self->move(touchId, *pt, widget));
}

//  QTouchEventWidgetSequence &QTest::QTouchEventWidgetSequence::release(int
//      touchId, const QPoint &pt, QWidget *widget)
extern "C" Q_DECL_EXPORT
QTest::QTouchEventWidgetSequence *ritual_ZN5QTest25QTouchEventWidgetSequence7releaseEiRK6QPointP7QWidget(
    QTest::QTouchEventWidgetSequence *self,
    int touchId,
    const QPoint *pt,
    QWidget *widget) {
  return &(self->release(touchId, *pt, widget));
}

//  QTouchEventWidgetSequence
//      &QTest::QTouchEventWidgetSequence::stationary(int touchId)
extern "C" Q_DECL_EXPORT
QTest::QTouchEventWidgetSequence *ritual_ZN5QTest25QTouchEventWidgetSequence10stationaryEi(
    QTest::QTouchEventWidgetSequence *self,
    int touchId) {
  return &(self->stationary(touchId));
}

//  bool QTest::QTouchEventWidgetSequence::commit(bool processEvents)
extern "C" Q_DECL_EXPORT
bool ritual_ZN5QTest25QTouchEventWidgetSequence6commitEb(
    QTest::QTouchEventWidgetSequence *self,
    bool processEvents) {
  return self->commit(processEvents);
}



//  a Python function taken by a CuteQTest_QTouchEventWidgetSequence, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QTest_QTouchEventWidgetSequence(
    QTest::QTouchEventWidgetSequence *self,
    const char *key,
    void *call) {
  return static_cast<CuteQTest_QTouchEventWidgetSequence *>(self)->take(key, call);
}

//  bool QTest::QTouchEventWidgetSequence::commit(bool processEvents)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN5QTest25QTouchEventWidgetSequence6commitEb(
    QTest::QTouchEventWidgetSequence *self,
    bool processEvents) {
  return self->QTest::QTouchEventWidgetSequence::commit(processEvents);
}

//  QTouchEventWidgetSequence
//      &QTest::QTouchEventWidgetSequence::stationary(int touchId)
//  Written by hand on 2026-12-12: Qt's own 'stationary', past the Cute++
//  class, for the cute function of a sequence Python made, whose Cute++
//  class may hand the call on to Python; as
//  'ritual_own_ZN5QTest25QTouchEventWidgetSequence6commitEb'. Named as a
//  hand's, not 'ritual_own_...': RitualGenerator writes no Cute++ function
//  for 'stationary', which gives a reference, and RetakeExpert takes out
//  each 'ritual_own_...' it does not write.
extern "C" Q_DECL_EXPORT
QTest::QTouchEventWidgetSequence *ritual_cute_touch_widget_sequence_stationary_own(
    QTest::QTouchEventWidgetSequence *self,
    int touchId) {
  return &(self->QTest::QTouchEventWidgetSequence::stationary(touchId));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTest::QTouchEventWidgetSequence::QTouchEventWidgetSequence(const
//      QTest::QTouchEventWidgetSequence &other)
extern "C" Q_DECL_EXPORT
QTest::QTouchEventWidgetSequence *ritual_ZN5QTest25QTouchEventWidgetSequenceC1ERKS0_(
    const QTest::QTouchEventWidgetSequence *other) {
  return new CuteQTest_QTouchEventWidgetSequence(*other);
}



//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTest::QTouchEventWidgetSequence, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTest_QTouchEventWidgetSequence() {
  return new QMetaType(QMetaType::fromType<QTest::QTouchEventWidgetSequence>());
}
