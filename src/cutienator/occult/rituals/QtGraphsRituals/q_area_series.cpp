//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/qareaseries.h, Qt 6.12.0. Changes made here are lost, save the
//  six rituals of 'gradient' and 'selectedGradient', after
//  ritual_ZN11QAreaSeries18lowerSeriesChangedEv, the destructor of
//  CuteQAreaSeries, and cuteLetEdgeGo with the four rituals that call it,
//  written by hand on 2026-12-16, and the look at some properties
//  ('cuteChecked'), written by hand on 2026-12-23, and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <QtGraphs/qgraphsglobal.h>
#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area))
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qareaseries.h>
#include <QtCore/qstring.h>
#include <QtGui/qcolor.h>
#include <QtCore/qpoint.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qhash.h>
#include <QtCore/qpointer.h>
#include <QtQuick/qquickitem.h>
#include <cstring>

//  Has an object let go of one that goes; written by hand in
//  q_abstract_series.cpp.
void cuteNoteHeld(
    QObject *user,
    QObject *held,
    void (*letGo)(QObject *user, QObject *gone));

//  Written by hand on 2026-12-16 (the ledger's P122): an edge of the area
//  goes.
static void cuteLetEdgeGo(QObject *user, QObject *gone) {
  QAreaSeries *area = static_cast<QAreaSeries *>(user);
  if (static_cast<QObject *>(area->upperSeries()) == gone)
    area->setUpperSeries(nullptr);
  if (static_cast<QObject *>(area->lowerSeries()) == gone)
    area->setLowerSeries(nullptr);
}

//  A QAreaSeries that Python can take functions over in. Every QAreaSeries
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQAreaSeriesCall0)(const void *, int *);
typedef void (*CuteQAreaSeriesCall1)(const void *, int *);
typedef void (*CuteQAreaSeriesCall2)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAreaSeriesCall3)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQAreaSeriesCall4)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAreaSeriesCall5)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAreaSeriesCall6)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAreaSeriesCall7)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAreaSeriesCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQAreaSeriesCall9)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
//  Written by hand in q_abstract_series.cpp.
void cuteLeaveGraph(QAbstractSeries *series);

class CuteQAreaSeries : public QAreaSeries {
public:
  using QAreaSeries::QAreaSeries;

  //  Written by hand on 2026-12-16: a series that goes gets out of its graph
  //  while it is still whole; see 'cuteLeaveGraph'.
  ~CuteQAreaSeries() override {
    cuteLeaveGraph(this);
  }

  void *taken[10] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK15QAbstractSeries4typeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[2] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[9] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  QAbstractSeries::SeriesType QAreaSeries::type() const
  QAbstractSeries::SeriesType type() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAreaSeriesCall0 cuteCall = reinterpret_cast<CuteQAreaSeriesCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAbstractSeries::SeriesType>(cuteGiven);
    }
    return QAreaSeries::type();
  }

  //  void QAbstractSeries::classBegin()
  void classBegin() override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAreaSeriesCall1 cuteCall = reinterpret_cast<CuteQAreaSeriesCall1>(taken[1]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSeries::classBegin();
  }

  //  void QAbstractSeries::componentComplete()
  void componentComplete() override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAreaSeriesCall2 cuteCall = reinterpret_cast<CuteQAreaSeriesCall2>(taken[2]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractSeries::componentComplete();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAreaSeriesCall3 cuteCall = reinterpret_cast<CuteQAreaSeriesCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAreaSeriesCall4 cuteCall = reinterpret_cast<CuteQAreaSeriesCall4>(taken[4]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQAreaSeriesCall5 cuteCall = reinterpret_cast<CuteQAreaSeriesCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQAreaSeriesCall6 cuteCall = reinterpret_cast<CuteQAreaSeriesCall6>(taken[6]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQAreaSeriesCall7 cuteCall = reinterpret_cast<CuteQAreaSeriesCall7>(taken[7]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQAreaSeriesCall8 cuteCall = reinterpret_cast<CuteQAreaSeriesCall8>(taken[8]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQAreaSeriesCall9 cuteCall = reinterpret_cast<CuteQAreaSeriesCall9>(taken[9]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;
  //  By hand on 2026-12-23 (the ledger's P250): what asks the cute class
  //  before Qt reads or writes some properties, and the list of these; see
  //  'cuteCheckedProperty' of cute_slot_object.
  bool (*cuteChecked)(QObject *, const void *, QMetaObject::Call, int,
                      void **) = nullptr;
  const void *cuteCheckedList = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QAreaSeries::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    //  By hand on 2026-12-23: that function and its list, and each read
    //  and write of a property handed to it.
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757467) {
      cuteChecked = reinterpret_cast<bool (*)(
          QObject *, const void *, QMetaObject::Call, int, void **)>(
          cuteArguments[0]);
      cuteCheckedList = cuteArguments[1];
      return 1;
    }
    if (cuteChecked
        && cuteChecked(this, cuteCheckedList, cuteKind, cuteIndex,
                       cuteArguments))
      return -1;
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return QAreaSeries::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QAreaSeries::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK11QAreaSeries10metaObjectEv(
    const QAreaSeries *self) {
  return self->metaObject();
}

//  void *QAreaSeries::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN11QAreaSeries11qt_metacastEPKc(
    QAreaSeries *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QAreaSeries::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN11QAreaSeries11qt_metacallEN11QMetaObject4CallEiPPv(
    QAreaSeries *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QAreaSeries::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN11QAreaSeries2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QAreaSeries::tr(s, c, n));
}

//  QAreaSeries::QAreaSeries(QObject *parent)
extern "C" Q_DECL_EXPORT
QAreaSeries *ritual_ZN11QAreaSeriesC1EP7QObject(QObject *parent) {
  return new CuteQAreaSeries(parent);
}

//  QAreaSeries::~QAreaSeries()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeriesD1Ev(QAreaSeries *self) {
  delete self;
}

//  QAbstractSeries::SeriesType QAreaSeries::type() const
extern "C" Q_DECL_EXPORT
QAbstractSeries::SeriesType ritual_ZNK11QAreaSeries4typeEv(
    const QAreaSeries *self) {
  return self->type();
}

//  QColor QAreaSeries::color() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK11QAreaSeries5colorEv(const QAreaSeries *self) {
  return new QColor(self->color());
}

//  void QAreaSeries::setColor(QColor newColor)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries8setColorE6QColor(
    QAreaSeries *self,
    const QColor *newColor) {
  self->setColor(*newColor);
}

//  QColor QAreaSeries::selectedColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK11QAreaSeries13selectedColorEv(const QAreaSeries *self) {
  return new QColor(self->selectedColor());
}

//  void QAreaSeries::setSelectedColor(QColor newColor)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries16setSelectedColorE6QColor(
    QAreaSeries *self,
    const QColor *newColor) {
  self->setSelectedColor(*newColor);
}

//  QColor QAreaSeries::borderColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK11QAreaSeries11borderColorEv(const QAreaSeries *self) {
  return new QColor(self->borderColor());
}

//  void QAreaSeries::setBorderColor(QColor newBorderColor)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries14setBorderColorE6QColor(
    QAreaSeries *self,
    const QColor *newBorderColor) {
  self->setBorderColor(*newBorderColor);
}

//  QColor QAreaSeries::selectedBorderColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK11QAreaSeries19selectedBorderColorEv(
    const QAreaSeries *self) {
  return new QColor(self->selectedBorderColor());
}

//  void QAreaSeries::setSelectedBorderColor(QColor newSelectedBorderColor)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries22setSelectedBorderColorE6QColor(
    QAreaSeries *self,
    const QColor *newSelectedBorderColor) {
  self->setSelectedBorderColor(*newSelectedBorderColor);
}

//  qreal QAreaSeries::borderWidth() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK11QAreaSeries11borderWidthEv(const QAreaSeries *self) {
  return self->borderWidth();
}

//  void QAreaSeries::setBorderWidth(qreal newBorderWidth)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries14setBorderWidthEd(
    QAreaSeries *self,
    qreal newBorderWidth) {
  self->setBorderWidth(newBorderWidth);
}

//  bool QAreaSeries::isSelected() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QAreaSeries10isSelectedEv(const QAreaSeries *self) {
  return self->isSelected();
}

//  void QAreaSeries::setSelected(bool newSelected)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries11setSelectedEb(
    QAreaSeries *self,
    bool newSelected) {
  self->setSelected(newSelected);
}

//  QXYSeries *QAreaSeries::upperSeries() const
extern "C" Q_DECL_EXPORT
QXYSeries *ritual_ZNK11QAreaSeries11upperSeriesEv(QAreaSeries *self) {
  QXYSeries *held = self->upperSeries();
  cuteNoteHeld(self, held, cuteLetEdgeGo);
  return held;
}

//  void QAreaSeries::setUpperSeries(QXYSeries *newUpperSeries)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries14setUpperSeriesEP9QXYSeries(
    QAreaSeries *self,
    QXYSeries *newUpperSeries) {
  cuteNoteHeld(self, newUpperSeries, cuteLetEdgeGo);
  self->setUpperSeries(newUpperSeries);
}

//  QXYSeries *QAreaSeries::lowerSeries() const
extern "C" Q_DECL_EXPORT
QXYSeries *ritual_ZNK11QAreaSeries11lowerSeriesEv(QAreaSeries *self) {
  QXYSeries *held = self->lowerSeries();
  cuteNoteHeld(self, held, cuteLetEdgeGo);
  return held;
}

//  void QAreaSeries::setLowerSeries(QXYSeries *newLowerSeries)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries14setLowerSeriesEP9QXYSeries(
    QAreaSeries *self,
    QXYSeries *newLowerSeries) {
  cuteNoteHeld(self, newLowerSeries, cuteLetEdgeGo);
  self->setLowerSeries(newLowerSeries);
}

//  void QAreaSeries::colorChanged(QColor newColor)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries12colorChangedE6QColor(
    QAreaSeries *self,
    const QColor *newColor) {
  self->colorChanged(*newColor);
}

//  void QAreaSeries::selectedColorChanged(QColor newSelectedColor)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries20selectedColorChangedE6QColor(
    QAreaSeries *self,
    const QColor *newSelectedColor) {
  self->selectedColorChanged(*newSelectedColor);
}

//  void QAreaSeries::borderColorChanged(QColor newBorderColor)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries18borderColorChangedE6QColor(
    QAreaSeries *self,
    const QColor *newBorderColor) {
  self->borderColorChanged(*newBorderColor);
}

//  void QAreaSeries::selectedBorderColorChanged(QColor
//      newSelectedBorderColor)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries26selectedBorderColorChangedE6QColor(
    QAreaSeries *self,
    const QColor *newSelectedBorderColor) {
  self->selectedBorderColorChanged(*newSelectedBorderColor);
}

//  void QAreaSeries::borderWidthChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries18borderWidthChangedEv(QAreaSeries *self) {
  self->borderWidthChanged();
}

//  void QAreaSeries::selectedChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries15selectedChangedEv(QAreaSeries *self) {
  self->selectedChanged();
}

//  void QAreaSeries::upperSeriesChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries18upperSeriesChangedEv(QAreaSeries *self) {
  self->upperSeriesChanged();
}

//  void QAreaSeries::lowerSeriesChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries18lowerSeriesChangedEv(QAreaSeries *self) {
  self->lowerSeriesChanged();
}

//  Written by hand on 2026-12-16, the next six: QQuickShapeGradient is an
//  eldritch class, which Qt hands out here. Its header, a private one of
//  QtQuickShapes, is not needed for its address: it is built on QObject
//  alone, so its address is that of its QObject.

//  Which series had which gradient, of those a program was given or set. A
//  gradient goes with what it was made in, as with the series QML wrote it
//  inside of, and Qt does not tell another series that has it: it, and what
//  draws it, which lets go of one replaced with the next frame alone, go on
//  reading where it was. So as one goes, while it can still be read, each
//  series that has it is given none, and its graph lets go of it at once.
class CuteGradientUsers : public QObject {
public:
  QMultiHash<QObject *, QPointer<QAreaSeries>> users;

  void note(QAreaSeries *series, QQuickShapeGradient *gradient) {
    QObject *held = reinterpret_cast<QObject *>(gradient);
    if (!held || users.contains(held, QPointer<QAreaSeries>(series)))
      return;
    users.insert(held, QPointer<QAreaSeries>(series));
    connect(
        held, &QObject::destroyed, this, &CuteGradientUsers::forget,
        static_cast<Qt::ConnectionType>(
            Qt::DirectConnection | Qt::UniqueConnection));
  }

  void forget(QObject *gone) {
    const QList<QPointer<QAreaSeries>> found = users.values(gone);
    users.remove(gone);
    for (const QPointer<QAreaSeries> &series : found) {
      if (series && reinterpret_cast<QObject *>(series->gradient()) == gone)
        series->setGradient(nullptr);
      if (series && reinterpret_cast<QObject *>(
              series->selectedGradient()) == gone)
        series->setSelectedGradient(nullptr);
    }
    for (const QPointer<QAreaSeries> &series : found) {
      if (!series)
        continue;
      QObject *graph = reinterpret_cast<QObject *>(series->graph());
      if (QQuickItem *item = qobject_cast<QQuickItem *>(graph))
        item->ensurePolished();
    }
  }

  //  Never removed: Qt may remove a gradient as the program ends.
  static CuteGradientUsers *all() {
    static CuteGradientUsers *one = new CuteGradientUsers();
    return one;
  }
};

//  QQuickShapeGradient *QAreaSeries::gradient() const
extern "C" Q_DECL_EXPORT
QQuickShapeGradient *ritual_ZNK11QAreaSeries8gradientEv(
    QAreaSeries *self) {
  QQuickShapeGradient *given = self->gradient();
  CuteGradientUsers::all()->note(self, given);
  return given;
}

//  void QAreaSeries::setGradient(QQuickShapeGradient *newGradient)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries11setGradientEP19QQuickShapeGradient(
    QAreaSeries *self,
    QQuickShapeGradient *newGradient) {
  CuteGradientUsers::all()->note(self, self->gradient());
  CuteGradientUsers::all()->note(self, newGradient);
  self->setGradient(newGradient);
}

//  QQuickShapeGradient *QAreaSeries::selectedGradient() const
extern "C" Q_DECL_EXPORT
QQuickShapeGradient *ritual_ZNK11QAreaSeries16selectedGradientEv(
    QAreaSeries *self) {
  QQuickShapeGradient *given = self->selectedGradient();
  CuteGradientUsers::all()->note(self, given);
  return given;
}

//  void QAreaSeries::setSelectedGradient(QQuickShapeGradient
//      *newSelectedGradient)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries19setSelectedGradientEP19QQuickShapeGradient(
    QAreaSeries *self,
    QQuickShapeGradient *newSelectedGradient) {
  CuteGradientUsers::all()->note(self, self->selectedGradient());
  CuteGradientUsers::all()->note(self, newSelectedGradient);
  self->setSelectedGradient(newSelectedGradient);
}

//  void QAreaSeries::gradientChanged(QQuickShapeGradient *newGradient)
extern "C" Q_DECL_EXPORT
void ritual_cute_area_series_gradient_changed(
    QAreaSeries *self,
    QQuickShapeGradient *newGradient) {
  self->gradientChanged(newGradient);
}

//  void QAreaSeries::selectedGradientChanged(QQuickShapeGradient
//      *newGradient)
extern "C" Q_DECL_EXPORT
void ritual_cute_area_series_selected_gradient_changed(
    QAreaSeries *self,
    QQuickShapeGradient *newGradient) {
  self->selectedGradientChanged(newGradient);
}

//  void QAreaSeries::clicked(QPoint point)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries7clickedE6QPoint(
    QAreaSeries *self,
    const QPoint *point) {
  self->clicked(*point);
}

//  void QAreaSeries::doubleClicked(QPoint point)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries13doubleClickedE6QPoint(
    QAreaSeries *self,
    const QPoint *point) {
  self->doubleClicked(*point);
}

//  void QAreaSeries::pressed(QPoint point)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries7pressedE6QPoint(
    QAreaSeries *self,
    const QPoint *point) {
  self->pressed(*point);
}

//  void QAreaSeries::released(QPoint point)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QAreaSeries8releasedE6QPoint(
    QAreaSeries *self,
    const QPoint *point) {
  self->released(*point);
}

//  a Python function taken by a CuteQAreaSeries, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAreaSeries(
    QAreaSeries *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAreaSeries *>(self)->take(key, call);
}

//  the method list moc wrote for QAreaSeries, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QAreaSeries() {
  return &QAreaSeries::staticMetaObject;
}

//  QAbstractSeries::SeriesType QAreaSeries::type() const
extern "C" Q_DECL_EXPORT
QAbstractSeries::SeriesType ritual_own_ZNK11QAreaSeries4typeEv(
    const QAreaSeries *self) {
  return self->QAreaSeries::type();
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_area))
