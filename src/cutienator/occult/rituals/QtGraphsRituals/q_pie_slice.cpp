//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/qpieslice.h, Qt 6.12.0. Changes made here are lost, save
//  the functions 'cute...' at the top and the rituals that call them,
//  written by hand on 2026-12-16 (the ledger's P122) and kept by hand; see
//  bin/dev_tooling/by_hand.txt.
#include <QtGraphs/qgraphsglobal.h>
#if (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_donut_pie))
#include <QtGraphs/QtGraphs>
#include <QtGraphs/qpieslice.h>
#include <QtCore/qstring.h>
#include <QtGui/qcolor.h>
#include <QtGui/qfont.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/qmetatype.h>
#include <QtQml/QQmlListProperty>
#include <QtGraphs/QPieSlice>
#include <QtCore/qscopedvaluerollback.h>

//  Has a pie tell of the slices inside of its slices; written by hand in
//  q_pie_series.cpp.
void cuteNotePie(QPieSeries *pie);

//  The pie or the slice whose 'replace' runs; see q_pie_series.cpp.
extern QObject *cuteReplacing;

//  Has an object let go of one that goes; written by hand in
//  q_abstract_series.cpp.
void cuteNoteHeld(
    QObject *user,
    QObject *held,
    void (*letGo)(QObject *user, QObject *gone));

//  Written by hand on 2026-12-16 (the ledger's P122): a slice inside of the
//  slice goes.
static void cuteLetSubSliceGo(QObject *user, QObject *gone) {
  QPieSlice *outer = static_cast<QPieSlice *>(user);
  QPieSlice *slice = static_cast<QPieSlice *>(gone);
  if (outer != cuteReplacing && outer->subSlices().contains(slice))
    outer->take(slice);
}

//  A QPieSlice that Python can take functions over in. Every QPieSlice
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPieSliceCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQPieSliceCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPieSliceCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPieSliceCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPieSliceCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPieSliceCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQPieSliceCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQPieSlice : public QPieSlice {
public:
  using QPieSlice::QPieSlice;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQPieSliceCall0 cuteCall = reinterpret_cast<CuteQPieSliceCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQPieSliceCall1 cuteCall = reinterpret_cast<CuteQPieSliceCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQPieSliceCall2 cuteCall = reinterpret_cast<CuteQPieSliceCall2>(taken[2]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQPieSliceCall3 cuteCall = reinterpret_cast<CuteQPieSliceCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQPieSliceCall4 cuteCall = reinterpret_cast<CuteQPieSliceCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQPieSliceCall5 cuteCall = reinterpret_cast<CuteQPieSliceCall5>(taken[5]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQPieSliceCall6 cuteCall = reinterpret_cast<CuteQPieSliceCall6>(taken[6]);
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

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QPieSlice::metaObject();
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
    return QPieSlice::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QPieSlice::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK9QPieSlice10metaObjectEv(
    const QPieSlice *self) {
  return self->metaObject();
}

//  void *QPieSlice::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN9QPieSlice11qt_metacastEPKc(QPieSlice *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int QPieSlice::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN9QPieSlice11qt_metacallEN11QMetaObject4CallEiPPv(
    QPieSlice *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QPieSlice::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN9QPieSlice2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QPieSlice::tr(s, c, n));
}

//  QPieSlice::QPieSlice(QObject *parent)
extern "C" Q_DECL_EXPORT
QPieSlice *ritual_ZN9QPieSliceC1EP7QObject(QObject *parent) {
  return new CuteQPieSlice(parent);
}

//  QPieSlice::QPieSlice(const QString &label, qreal value, QObject *parent)
extern "C" Q_DECL_EXPORT
QPieSlice *ritual_ZN9QPieSliceC1ERK7QStringdP7QObject(
    const QString *label,
    qreal value,
    QObject *parent) {
  return new CuteQPieSlice(*label, value, parent);
}

//  QPieSlice::~QPieSlice()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSliceD1Ev(QPieSlice *self) {
  delete self;
}

//  QQmlListProperty<QPieSlice> QPieSlice::sliceChildren()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QPieSlice> *ritual_ZN9QPieSlice13sliceChildrenEv(
    QPieSlice *self) {
  return new QQmlListProperty<QPieSlice>(self->sliceChildren());
}

//  void QPieSlice::setLabel(const QString &label)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice8setLabelERK7QString(
    QPieSlice *self,
    const QString *label) {
  self->setLabel(*label);
}

//  QString QPieSlice::label() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9QPieSlice5labelEv(const QPieSlice *self) {
  return new QString(self->label());
}

//  void QPieSlice::setLabelVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice15setLabelVisibleEb(QPieSlice *self, bool visible) {
  self->setLabelVisible(visible);
}

//  bool QPieSlice::isLabelVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QPieSlice14isLabelVisibleEv(const QPieSlice *self) {
  return self->isLabelVisible();
}

//  void QPieSlice::setLabelPosition(LabelPosition position)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice16setLabelPositionENS_13LabelPositionE(
    QPieSlice *self,
    QPieSlice::LabelPosition position) {
  self->setLabelPosition(position);
}

//  LabelPosition QPieSlice::labelPosition()
extern "C" Q_DECL_EXPORT
QPieSlice::LabelPosition ritual_ZN9QPieSlice13labelPositionEv(
    QPieSlice *self) {
  return self->labelPosition();
}

//  void QPieSlice::setLabelColor(QColor color)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice13setLabelColorE6QColor(
    QPieSlice *self,
    const QColor *color) {
  self->setLabelColor(*color);
}

//  QColor QPieSlice::labelColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK9QPieSlice10labelColorEv(const QPieSlice *self) {
  return new QColor(self->labelColor());
}

//  void QPieSlice::setLabelFont(const QFont &font)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice12setLabelFontERK5QFont(
    QPieSlice *self,
    const QFont *font) {
  self->setLabelFont(*font);
}

//  QFont QPieSlice::labelFont() const
extern "C" Q_DECL_EXPORT
QFont *ritual_ZNK9QPieSlice9labelFontEv(const QPieSlice *self) {
  return new QFont(self->labelFont());
}

//  void QPieSlice::setLabelArmLengthFactor(qreal factor)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice23setLabelArmLengthFactorEd(
    QPieSlice *self,
    qreal factor) {
  self->setLabelArmLengthFactor(factor);
}

//  qreal QPieSlice::labelArmLengthFactor() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK9QPieSlice20labelArmLengthFactorEv(const QPieSlice *self) {
  return self->labelArmLengthFactor();
}

//  void QPieSlice::setColor(QColor color)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice8setColorE6QColor(
    QPieSlice *self,
    const QColor *color) {
  self->setColor(*color);
}

//  QColor QPieSlice::color() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK9QPieSlice5colorEv(const QPieSlice *self) {
  return new QColor(self->color());
}

//  void QPieSlice::setBorderColor(QColor color)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice14setBorderColorE6QColor(
    QPieSlice *self,
    const QColor *color) {
  self->setBorderColor(*color);
}

//  QColor QPieSlice::borderColor() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK9QPieSlice11borderColorEv(const QPieSlice *self) {
  return new QColor(self->borderColor());
}

//  void QPieSlice::setBorderWidth(qreal borderWidth)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice14setBorderWidthEd(
    QPieSlice *self,
    qreal borderWidth) {
  self->setBorderWidth(borderWidth);
}

//  qreal QPieSlice::borderWidth() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK9QPieSlice11borderWidthEv(const QPieSlice *self) {
  return self->borderWidth();
}

//  void QPieSlice::setValue(qreal value)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice8setValueEd(QPieSlice *self, qreal value) {
  self->setValue(value);
}

//  qreal QPieSlice::value() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK9QPieSlice5valueEv(const QPieSlice *self) {
  return self->value();
}

//  void QPieSlice::setExploded(bool exploded)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice11setExplodedEb(QPieSlice *self, bool exploded) {
  self->setExploded(exploded);
}

//  bool QPieSlice::isExploded() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QPieSlice10isExplodedEv(const QPieSlice *self) {
  return self->isExploded();
}

//  void QPieSlice::setExplodeDistanceFactor(qreal factor)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice24setExplodeDistanceFactorEd(
    QPieSlice *self,
    qreal factor) {
  self->setExplodeDistanceFactor(factor);
}

//  qreal QPieSlice::explodeDistanceFactor() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK9QPieSlice21explodeDistanceFactorEv(const QPieSlice *self) {
  return self->explodeDistanceFactor();
}

//  qreal QPieSlice::percentage() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK9QPieSlice10percentageEv(const QPieSlice *self) {
  return self->percentage();
}

//  qreal QPieSlice::startAngle() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK9QPieSlice10startAngleEv(const QPieSlice *self) {
  return self->startAngle();
}

//  qreal QPieSlice::angleSpan() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK9QPieSlice9angleSpanEv(const QPieSlice *self) {
  return self->angleSpan();
}

//  QPieSeries *QPieSlice::series() const
extern "C" Q_DECL_EXPORT
QPieSeries *ritual_ZNK9QPieSlice6seriesEv(const QPieSlice *self) {
  return self->series();
}

//  bool QPieSlice::append(QPieSlice *slice)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QPieSlice6appendEPS_(QPieSlice *self, QPieSlice *slice) {
  cuteNotePie(self->series());
  cuteNoteHeld(self, slice, cuteLetSubSliceGo);
  return self->append(slice);
}

//  bool QPieSlice::append(const QList<QPieSlice *> &slices)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QPieSlice6appendERK5QListIPS_E(
    QPieSlice *self,
    const QList<QPieSlice *> *slices) {
  cuteNotePie(self->series());
  for (QPieSlice *slice : *slices)
    cuteNoteHeld(self, slice, cuteLetSubSliceGo);
  return self->append(*slices);
}

//  bool QPieSlice::insert(qsizetype index, QPieSlice *slice)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QPieSlice6insertExPS_(
    QPieSlice *self,
    qsizetype index,
    QPieSlice *slice) {
  cuteNotePie(self->series());
  cuteNoteHeld(self, slice, cuteLetSubSliceGo);
  return self->insert(index, slice);
}

//  bool QPieSlice::remove(QPieSlice *slice)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QPieSlice6removeEPS_(QPieSlice *self, QPieSlice *slice) {
  cuteNotePie(self->series());
  return self->remove(slice);
}

//  void QPieSlice::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice5clearEv(QPieSlice *self) {
  cuteNotePie(self->series());
  self->clear();
}

//  QPieSlice *QPieSlice::append(const QString &label, qreal value)
extern "C" Q_DECL_EXPORT
QPieSlice *ritual_ZN9QPieSlice6appendERK7QStringd(
    QPieSlice *self,
    const QString *label,
    qreal value) {
  cuteNotePie(self->series());
  QPieSlice *held = self->append(*label, value);
  cuteNoteHeld(self, held, cuteLetSubSliceGo);
  return held;
}

//  QPieSlice *QPieSlice::at(qsizetype index) const
extern "C" Q_DECL_EXPORT
QPieSlice *ritual_ZNK9QPieSlice2atEx(
    QPieSlice *self,
    qsizetype index) {
  cuteNotePie(self->series());
  QPieSlice *held = self->at(index);
  cuteNoteHeld(self, held, cuteLetSubSliceGo);
  return held;
}

//  QPieSlice *QPieSlice::find(const QString &label) const
extern "C" Q_DECL_EXPORT
QPieSlice *ritual_ZNK9QPieSlice4findERK7QString(
    QPieSlice *self,
    const QString *label) {
  cuteNotePie(self->series());
  QPieSlice *held = self->find(*label);
  cuteNoteHeld(self, held, cuteLetSubSliceGo);
  return held;
}

//  bool QPieSlice::replace(qsizetype index, QPieSlice *slice)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QPieSlice7replaceExPS_(
    QPieSlice *self,
    qsizetype index,
    QPieSlice *slice) {
  const QScopedValueRollback<QObject *> busy(cuteReplacing, self);
  cuteNotePie(self->series());
  cuteNoteHeld(self, slice, cuteLetSubSliceGo);
  return self->replace(index, slice);
}

//  void QPieSlice::removeMultiple(qsizetype index, int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice14removeMultipleExi(
    QPieSlice *self,
    qsizetype index,
    int count) {
  cuteNotePie(self->series());
  self->removeMultiple(index, count);
}

//  bool QPieSlice::remove(qsizetype index)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QPieSlice6removeEx(QPieSlice *self, qsizetype index) {
  cuteNotePie(self->series());
  return self->remove(index);
}

//  bool QPieSlice::replace(QPieSlice *oldSlice, QPieSlice *newSlice)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QPieSlice7replaceEPS_S0_(
    QPieSlice *self,
    QPieSlice *oldSlice,
    QPieSlice *newSlice) {
  const QScopedValueRollback<QObject *> busy(cuteReplacing, self);
  cuteNotePie(self->series());
  cuteNoteHeld(self, newSlice, cuteLetSubSliceGo);
  return self->replace(oldSlice, newSlice);
}

//  bool QPieSlice::replaceAll(const QList<QPieSlice *> &slices)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QPieSlice10replaceAllERK5QListIPS_E(
    QPieSlice *self,
    const QList<QPieSlice *> *slices) {
  const QScopedValueRollback<QObject *> busy(cuteReplacing, self);
  cuteNotePie(self->series());
  for (QPieSlice *slice : *slices)
    cuteNoteHeld(self, slice, cuteLetSubSliceGo);
  return self->replaceAll(*slices);
}

//  bool QPieSlice::take(QPieSlice *slice)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QPieSlice4takeEPS_(QPieSlice *self, QPieSlice *slice) {
  cuteNotePie(self->series());
  return self->take(slice);
}

//  QList<QPieSlice *> QPieSlice::subSlices() const
extern "C" Q_DECL_EXPORT
QList<QPieSlice *> *ritual_ZNK9QPieSlice9subSlicesEv(QPieSlice *self) {
  cuteNotePie(self->series());
  const QList<QPieSlice *> held = self->subSlices();
  for (QPieSlice *slice : held)
    cuteNoteHeld(self, slice, cuteLetSubSliceGo);
  return new QList<QPieSlice *>(held);
}

//  qsizetype QPieSlice::subSlicesCount() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK9QPieSlice14subSlicesCountEv(const QPieSlice *self) {
  return self->subSlicesCount();
}

//  bool QPieSlice::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QPieSlice7isEmptyEv(const QPieSlice *self) {
  return self->isEmpty();
}

//  qreal QPieSlice::subSlicesSum() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK9QPieSlice12subSlicesSumEv(const QPieSlice *self) {
  return self->subSlicesSum();
}

//  void QPieSlice::setSubSlicesRatio(qreal subSlicesRatio)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice17setSubSlicesRatioEd(
    QPieSlice *self,
    qreal subSlicesRatio) {
  self->setSubSlicesRatio(subSlicesRatio);
}

//  qreal QPieSlice::subSlicesRatio() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK9QPieSlice14subSlicesRatioEv(const QPieSlice *self) {
  return self->subSlicesRatio();
}

//  void QPieSlice::labelChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice12labelChangedEv(QPieSlice *self) {
  self->labelChanged();
}

//  void QPieSlice::labelVisibleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice19labelVisibleChangedEv(QPieSlice *self) {
  self->labelVisibleChanged();
}

//  void QPieSlice::labelFontChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice16labelFontChangedEv(QPieSlice *self) {
  self->labelFontChanged();
}

//  void QPieSlice::labelColorChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice17labelColorChangedEv(QPieSlice *self) {
  self->labelColorChanged();
}

//  void QPieSlice::valueChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice12valueChangedEv(QPieSlice *self) {
  self->valueChanged();
}

//  void QPieSlice::explodedChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice15explodedChangedEv(QPieSlice *self) {
  self->explodedChanged();
}

//  void QPieSlice::explodeDistanceFactorChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice28explodeDistanceFactorChangedEv(QPieSlice *self) {
  self->explodeDistanceFactorChanged();
}

//  void QPieSlice::percentageChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice17percentageChangedEv(QPieSlice *self) {
  self->percentageChanged();
}

//  void QPieSlice::startAngleChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice17startAngleChangedEv(QPieSlice *self) {
  self->startAngleChanged();
}

//  void QPieSlice::angleSpanChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice16angleSpanChangedEv(QPieSlice *self) {
  self->angleSpanChanged();
}

//  void QPieSlice::sliceChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice12sliceChangedEv(QPieSlice *self) {
  self->sliceChanged();
}

//  void QPieSlice::labelPositionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice20labelPositionChangedEv(QPieSlice *self) {
  self->labelPositionChanged();
}

//  void QPieSlice::labelArmLengthFactorChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice27labelArmLengthFactorChangedEv(QPieSlice *self) {
  self->labelArmLengthFactorChanged();
}

//  void QPieSlice::colorChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice12colorChangedEv(QPieSlice *self) {
  self->colorChanged();
}

//  void QPieSlice::borderColorChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice18borderColorChangedEv(QPieSlice *self) {
  self->borderColorChanged();
}

//  void QPieSlice::borderWidthChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice18borderWidthChangedEv(QPieSlice *self) {
  self->borderWidthChanged();
}

//  void QPieSlice::subSlicesAdded(const QList<QPieSlice *> &slices)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice14subSlicesAddedERK5QListIPS_E(
    QPieSlice *self,
    const QList<QPieSlice *> *slices) {
  self->subSlicesAdded(*slices);
}

//  void QPieSlice::subSlicesRemoved(const QList<QPieSlice *> &slices)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice16subSlicesRemovedERK5QListIPS_E(
    QPieSlice *self,
    const QList<QPieSlice *> *slices) {
  self->subSlicesRemoved(*slices);
}

//  void QPieSlice::subSlicesReplaced(const QList<QPieSlice *> &slices)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice17subSlicesReplacedERK5QListIPS_E(
    QPieSlice *self,
    const QList<QPieSlice *> *slices) {
  self->subSlicesReplaced(*slices);
}

//  void QPieSlice::subSlicesCountChanged(qsizetype count)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice21subSlicesCountChangedEx(
    QPieSlice *self,
    qsizetype count) {
  self->subSlicesCountChanged(count);
}

//  void QPieSlice::subSlicesSumChanged(qreal sum)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice19subSlicesSumChangedEd(QPieSlice *self, qreal sum) {
  self->subSlicesSumChanged(sum);
}

//  void QPieSlice::subSlicesRatioChanged(qreal newSubSlicesRatio)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QPieSlice21subSlicesRatioChangedEd(
    QPieSlice *self,
    qreal newSubSlicesRatio) {
  self->subSlicesRatioChanged(newSubSlicesRatio);
}

//  a Python function taken by a CuteQPieSlice, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QPieSlice(QPieSlice *self, const char *key, void *call) {
  return static_cast<CuteQPieSlice *>(self)->take(key, call);
}

//  the method list moc wrote for QPieSlice, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QPieSlice() {
  return &QPieSlice::staticMetaObject;
}

//  QList<QPieSlice *>::QList()
extern "C" Q_DECL_EXPORT
QList<QPieSlice *> *ritual_list_make_QPieSlice_ptr() {
  return new QList<QPieSlice *>();
}

//  void QList<QPieSlice *>::append(const QPieSlice * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QPieSlice_ptr(
    QList<QPieSlice *> *self,
    QPieSlice *element) {
  self->append(element);
}

//  qsizetype QList<QPieSlice *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QPieSlice_ptr(const QList<QPieSlice *> *self) {
  return self->size();
}

//  const QPieSlice * &QList<QPieSlice *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QPieSlice *ritual_list_at_QPieSlice_ptr(
    const QList<QPieSlice *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QPieSlice *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QPieSlice_ptr(QList<QPieSlice *> *self) {
  delete self;
}

//  the QMetaType of QList<QPieSlice *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QPieSlice_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QPieSlice *>>());
}

//  the QMetaSequence of QList<QPieSlice *>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QPieSlice_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QPieSlice *>>());
}

//  a QQmlListProperty<QPieSlice> a ritual of QPieSlice gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QPieSlice__QQmlListProperty_QPieSlice(
    QQmlListProperty<QPieSlice> *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_2d)) && (!(!QT_CONFIG(graphs_2d_area) && !QT_CONFIG(graphs_2d_bar) && !QT_CONFIG(graphs_2d_donut_pie) && !QT_CONFIG(graphs_2d_line) && !QT_CONFIG(graphs_2d_scatter) && !QT_CONFIG(graphs_2d_spline) && !QT_CONFIG(graphs_2d_custom))) && (QT_CONFIG(graphs_2d_donut_pie))
