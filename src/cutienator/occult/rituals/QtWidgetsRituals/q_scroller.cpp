//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qscroller.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(scroller)
#if QT_CONFIG(scroller)
#include <QtWidgets/qscroller.h>
#include <QtCore/qstring.h>
#include <QtCore/qpoint.h>
#if QT_CONFIG(scroller)
#include <QtWidgets/qscrollerproperties.h>
#endif
#include <QtCore/qrect.h>
#include <QtCore/qlist.h>

//  const QMetaObject *QScroller::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK9QScroller10metaObjectEv(
    const QScroller *self) {
  return self->metaObject();
}

//  void *QScroller::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN9QScroller11qt_metacastEPKc(QScroller *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int QScroller::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN9QScroller11qt_metacallEN11QMetaObject4CallEiPPv(
    QScroller *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QScroller::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN9QScroller2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QScroller::tr(s, c, n));
}

//  bool QScroller::hasScroller(QObject *target)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QScroller11hasScrollerEP7QObject(QObject *target) {
  return QScroller::hasScroller(target);
}

//  QScroller *QScroller::scroller(QObject *target)
extern "C" Q_DECL_EXPORT
QScroller *ritual_ZN9QScroller8scrollerEP7QObject(QObject *target) {
  return QScroller::scroller(target);
}

//  const QScroller *QScroller::scroller(const QObject *target)
extern "C" Q_DECL_EXPORT
const QScroller *ritual_ZN9QScroller8scrollerEPK7QObject(
    const QObject *target) {
  return QScroller::scroller(target);
}

#if !defined(QT_NO_GESTURES)
//  Qt::GestureType QScroller::grabGesture(QObject *target,
//      ScrollerGestureType gestureType)
extern "C" Q_DECL_EXPORT
Qt::GestureType ritual_ZN9QScroller11grabGestureEP7QObjectNS_19ScrollerGestureTypeE(
    QObject *target,
    QScroller::ScrollerGestureType gestureType) {
  return QScroller::grabGesture(target, gestureType);
}
#endif  // !defined(QT_NO_GESTURES)

#if !defined(QT_NO_GESTURES)
//  Qt::GestureType QScroller::grabbedGesture(QObject *target)
extern "C" Q_DECL_EXPORT
Qt::GestureType ritual_ZN9QScroller14grabbedGestureEP7QObject(
    QObject *target) {
  return QScroller::grabbedGesture(target);
}
#endif  // !defined(QT_NO_GESTURES)

#if !defined(QT_NO_GESTURES)
//  void QScroller::ungrabGesture(QObject *target)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QScroller13ungrabGestureEP7QObject(QObject *target) {
  QScroller::ungrabGesture(target);
}
#endif  // !defined(QT_NO_GESTURES)

//  QList<QScroller *> QScroller::activeScrollers()
extern "C" Q_DECL_EXPORT
QList<QScroller *> *ritual_ZN9QScroller15activeScrollersEv() {
  return new QList<QScroller *>(QScroller::activeScrollers());
}

//  QObject *QScroller::target() const
extern "C" Q_DECL_EXPORT
QObject *ritual_ZNK9QScroller6targetEv(const QScroller *self) {
  return self->target();
}

//  State QScroller::state() const
extern "C" Q_DECL_EXPORT
QScroller::State ritual_ZNK9QScroller5stateEv(const QScroller *self) {
  return self->state();
}

//  bool QScroller::handleInput(Input input, const QPointF &position, qint64
//      timestamp)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QScroller11handleInputENS_5InputERK7QPointFx(
    QScroller *self,
    QScroller::Input input,
    const QPointF *position,
    qint64 timestamp) {
  return self->handleInput(input, *position, timestamp);
}

//  void QScroller::stop()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QScroller4stopEv(QScroller *self) {
  self->stop();
}

//  QPointF QScroller::velocity() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK9QScroller8velocityEv(const QScroller *self) {
  return new QPointF(self->velocity());
}

//  QPointF QScroller::finalPosition() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK9QScroller13finalPositionEv(const QScroller *self) {
  return new QPointF(self->finalPosition());
}

//  QPointF QScroller::pixelPerMeter() const
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZNK9QScroller13pixelPerMeterEv(const QScroller *self) {
  return new QPointF(self->pixelPerMeter());
}

//  QScrollerProperties QScroller::scrollerProperties() const
extern "C" Q_DECL_EXPORT
QScrollerProperties *ritual_ZNK9QScroller18scrollerPropertiesEv(
    const QScroller *self) {
  return new QScrollerProperties(self->scrollerProperties());
}

//  void QScroller::setSnapPositionsX(const QList<qreal> &positions)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QScroller17setSnapPositionsXERK5QListIdE(
    QScroller *self,
    const QList<qreal> *positions) {
  self->setSnapPositionsX(*positions);
}

//  void QScroller::setSnapPositionsX(qreal first, qreal interval)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QScroller17setSnapPositionsXEdd(
    QScroller *self,
    qreal first,
    qreal interval) {
  self->setSnapPositionsX(first, interval);
}

//  void QScroller::setSnapPositionsY(const QList<qreal> &positions)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QScroller17setSnapPositionsYERK5QListIdE(
    QScroller *self,
    const QList<qreal> *positions) {
  self->setSnapPositionsY(*positions);
}

//  void QScroller::setSnapPositionsY(qreal first, qreal interval)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QScroller17setSnapPositionsYEdd(
    QScroller *self,
    qreal first,
    qreal interval) {
  self->setSnapPositionsY(first, interval);
}

//  void QScroller::setScrollerProperties(const QScrollerProperties &prop)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QScroller21setScrollerPropertiesERK19QScrollerProperties(
    QScroller *self,
    const QScrollerProperties *prop) {
  self->setScrollerProperties(*prop);
}

//  void QScroller::scrollTo(const QPointF &pos)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QScroller8scrollToERK7QPointF(
    QScroller *self,
    const QPointF *pos) {
  self->scrollTo(*pos);
}

//  void QScroller::scrollTo(const QPointF &pos, int scrollTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QScroller8scrollToERK7QPointFi(
    QScroller *self,
    const QPointF *pos,
    int scrollTime) {
  self->scrollTo(*pos, scrollTime);
}

//  void QScroller::ensureVisible(const QRectF &rect, qreal xmargin, qreal
//      ymargin)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QScroller13ensureVisibleERK6QRectFdd(
    QScroller *self,
    const QRectF *rect,
    qreal xmargin,
    qreal ymargin) {
  self->ensureVisible(*rect, xmargin, ymargin);
}

//  void QScroller::ensureVisible(const QRectF &rect, qreal xmargin, qreal
//      ymargin, int scrollTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QScroller13ensureVisibleERK6QRectFddi(
    QScroller *self,
    const QRectF *rect,
    qreal xmargin,
    qreal ymargin,
    int scrollTime) {
  self->ensureVisible(*rect, xmargin, ymargin, scrollTime);
}

//  void QScroller::resendPrepareEvent()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QScroller18resendPrepareEventEv(QScroller *self) {
  self->resendPrepareEvent();
}

//  void QScroller::stateChanged(QScroller::State newstate)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QScroller12stateChangedENS_5StateE(
    QScroller *self,
    QScroller::State newstate) {
  self->stateChanged(newstate);
}

//  void QScroller::scrollerPropertiesChanged(const QScrollerProperties &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QScroller25scrollerPropertiesChangedERK19QScrollerProperties(
    QScroller *self,
    const QScrollerProperties *a0) {
  self->scrollerPropertiesChanged(*a0);
}

//  QScroller::QScroller(QObject *target)
extern "C" Q_DECL_EXPORT
QScroller *ritual_ZN9QScrollerC1EP7QObject(QObject *target) {
  return new QScroller(target);
}

//  QScroller::~QScroller()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QScrollerD1Ev(QScroller *self) {
  delete self;
}

//  QScrollerPrivate *QScroller::d_func()
extern "C" Q_DECL_EXPORT
QScrollerPrivate *ritual_ZN9QScroller6d_funcEv(QScroller *self) {
  return self->d_func();
}

//  const QScrollerPrivate *QScroller::d_func() const
extern "C" Q_DECL_EXPORT
const QScrollerPrivate *ritual_ZNK9QScroller6d_funcEv(
    const QScroller *self) {
  return self->d_func();
}

//  QList<QScroller *>::QList()
extern "C" Q_DECL_EXPORT
QList<QScroller *> *ritual_list_make_QScroller_ptr() {
  return new QList<QScroller *>();
}

//  void QList<QScroller *>::append(const QScroller * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QScroller_ptr(
    QList<QScroller *> *self,
    QScroller *element) {
  self->append(element);
}

//  qsizetype QList<QScroller *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QScroller_ptr(const QList<QScroller *> *self) {
  return self->size();
}

//  const QScroller * &QList<QScroller *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QScroller *ritual_list_at_QScroller_ptr(
    const QList<QScroller *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QScroller *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QScroller_ptr(QList<QScroller *> *self) {
  delete self;
}

#endif  // QT_CONFIG(scroller)
#endif  // QT_CONFIG(scroller)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(scroller)
#if QT_CONFIG(scroller)

//  reads the data member QScrollerPrivate * QScroller::d_ptr
extern "C" Q_DECL_EXPORT
QScrollerPrivate *ritual_get_9QScroller5d_ptr(QScroller *self) {
  return self->d_ptr;
}

//  writes the data member QScrollerPrivate * QScroller::d_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_9QScroller5d_ptr(QScroller *self, QScrollerPrivate *value) {
  self->d_ptr = value;
}

#endif  // QT_CONFIG(scroller)
#endif  // QT_CONFIG(scroller)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(scroller)
#if QT_CONFIG(scroller)

//  the QMetaType of QList<QScroller *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QScroller_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QScroller *>>());
}

//  the QMetaSequence of QList<QScroller *>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QScroller_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QScroller *>>());
}

#endif  // QT_CONFIG(scroller)
#endif  // QT_CONFIG(scroller)
