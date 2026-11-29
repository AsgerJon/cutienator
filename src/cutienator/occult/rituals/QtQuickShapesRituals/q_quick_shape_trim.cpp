//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshape_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshapesglobal_p.h>
#include <QtQuickShapes/QtQuickShapes>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshape_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>

//  const QMetaObject *QQuickShapeTrim::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK15QQuickShapeTrim10metaObjectEv(
    const QQuickShapeTrim *self) {
  return self->metaObject();
}

//  void *QQuickShapeTrim::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN15QQuickShapeTrim11qt_metacastEPKc(
    QQuickShapeTrim *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickShapeTrim::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN15QQuickShapeTrim11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickShapeTrim *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickShapeTrim::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15QQuickShapeTrim2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickShapeTrim::tr(s, c, n));
}

//  void QQuickShapeTrim::qt_qmlMarker_anonymous()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickShapeTrim22qt_qmlMarker_anonymousEv(
    QQuickShapeTrim *self) {
  self->qt_qmlMarker_anonymous();
}

//  QQuickShapeTrim::QQuickShapeTrim(QObject *parent)
extern "C" Q_DECL_EXPORT
QQuickShapeTrim *ritual_ZN15QQuickShapeTrimC1EP7QObject(QObject *parent) {
  return new QQuickShapeTrim(parent);
}

//  qreal QQuickShapeTrim::start() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK15QQuickShapeTrim5startEv(const QQuickShapeTrim *self) {
  return self->start();
}

//  void QQuickShapeTrim::setStart(qreal t)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickShapeTrim8setStartEd(QQuickShapeTrim *self, qreal t) {
  self->setStart(t);
}

//  qreal QQuickShapeTrim::end() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK15QQuickShapeTrim3endEv(const QQuickShapeTrim *self) {
  return self->end();
}

//  void QQuickShapeTrim::setEnd(qreal t)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickShapeTrim6setEndEd(QQuickShapeTrim *self, qreal t) {
  self->setEnd(t);
}

//  qreal QQuickShapeTrim::offset() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK15QQuickShapeTrim6offsetEv(const QQuickShapeTrim *self) {
  return self->offset();
}

//  void QQuickShapeTrim::setOffset(qreal t)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickShapeTrim9setOffsetEd(QQuickShapeTrim *self, qreal t) {
  self->setOffset(t);
}

//  void QQuickShapeTrim::startChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickShapeTrim12startChangedEv(QQuickShapeTrim *self) {
  self->startChanged();
}

//  void QQuickShapeTrim::endChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickShapeTrim10endChangedEv(QQuickShapeTrim *self) {
  self->endChanged();
}

//  void QQuickShapeTrim::offsetChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QQuickShapeTrim13offsetChangedEv(QQuickShapeTrim *self) {
  self->offsetChanged();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member qreal QQuickShapeTrim::m_start
extern "C" Q_DECL_EXPORT
qreal ritual_get_15QQuickShapeTrim7m_start(QQuickShapeTrim *self) {
  return self->m_start;
}

//  writes the data member qreal QQuickShapeTrim::m_start
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickShapeTrim7m_start(
    QQuickShapeTrim *self,
    qreal value) {
  self->m_start = value;
}

//  reads the data member qreal QQuickShapeTrim::m_end
extern "C" Q_DECL_EXPORT
qreal ritual_get_15QQuickShapeTrim5m_end(QQuickShapeTrim *self) {
  return self->m_end;
}

//  writes the data member qreal QQuickShapeTrim::m_end
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickShapeTrim5m_end(QQuickShapeTrim *self, qreal value) {
  self->m_end = value;
}

//  reads the data member qreal QQuickShapeTrim::m_offset
extern "C" Q_DECL_EXPORT
qreal ritual_get_15QQuickShapeTrim8m_offset(QQuickShapeTrim *self) {
  return self->m_offset;
}

//  writes the data member qreal QQuickShapeTrim::m_offset
extern "C" Q_DECL_EXPORT
void ritual_set_15QQuickShapeTrim8m_offset(
    QQuickShapeTrim *self,
    qreal value) {
  self->m_offset = value;
}
