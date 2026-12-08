//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickdraghandler_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickdraghandler_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGui/qvectornd.h>
#include <QtCore/qpoint.h>

//  Only a class built on QQuickDragHandler may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuickDragHandler : QQuickDragHandler {
  using QQuickDragHandler::wantsPointerEvent;
  using QQuickDragHandler::onActiveChanged;
};

//  const QMetaObject *QQuickDragHandler::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK17QQuickDragHandler10metaObjectEv(
    const QQuickDragHandler *self) {
  return self->metaObject();
}

//  void *QQuickDragHandler::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN17QQuickDragHandler11qt_metacastEPKc(
    QQuickDragHandler *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickDragHandler::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN17QQuickDragHandler11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickDragHandler *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickDragHandler::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QQuickDragHandler2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickDragHandler::tr(s, c, n));
}

//  QQuickDragHandler::QQuickDragHandler(QQuickItem *parent)
extern "C" Q_DECL_EXPORT
QQuickDragHandler *ritual_ZN17QQuickDragHandlerC1EP10QQuickItem(
    QQuickItem *parent) {
  return new QQuickDragHandler(parent);
}

//  void QQuickDragHandler::handlePointerEventImpl(QPointerEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickDragHandler22handlePointerEventImplEP13QPointerEvent(
    QQuickDragHandler *self,
    QPointerEvent *event) {
  self->handlePointerEventImpl(event);
}

//  QQuickDragAxis *QQuickDragHandler::xAxis()
extern "C" Q_DECL_EXPORT
QQuickDragAxis *ritual_ZN17QQuickDragHandler5xAxisEv(
    QQuickDragHandler *self) {
  return self->xAxis();
}

//  QQuickDragAxis *QQuickDragHandler::yAxis()
extern "C" Q_DECL_EXPORT
QQuickDragAxis *ritual_ZN17QQuickDragHandler5yAxisEv(
    QQuickDragHandler *self) {
  return self->yAxis();
}

#if QT_DEPRECATED_SINCE(6, 2)
//  QVector2D QQuickDragHandler::translation() const
extern "C" Q_DECL_EXPORT
QVector2D *ritual_ZNK17QQuickDragHandler11translationEv(
    const QQuickDragHandler *self) {
  return new QVector2D(self->translation());
}
#endif  // QT_DEPRECATED_SINCE(6, 2)

//  QVector2D QQuickDragHandler::activeTranslation() const
extern "C" Q_DECL_EXPORT
QVector2D *ritual_ZNK17QQuickDragHandler17activeTranslationEv(
    const QQuickDragHandler *self) {
  return new QVector2D(self->activeTranslation());
}

//  void QQuickDragHandler::setActiveTranslation(const QVector2D &trans)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickDragHandler20setActiveTranslationERK9QVector2D(
    QQuickDragHandler *self,
    const QVector2D *trans) {
  self->setActiveTranslation(*trans);
}

//  QVector2D QQuickDragHandler::persistentTranslation() const
extern "C" Q_DECL_EXPORT
QVector2D *ritual_ZNK17QQuickDragHandler21persistentTranslationEv(
    const QQuickDragHandler *self) {
  return new QVector2D(self->persistentTranslation());
}

//  void QQuickDragHandler::setPersistentTranslation(const QVector2D &trans)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickDragHandler24setPersistentTranslationERK9QVector2D(
    QQuickDragHandler *self,
    const QVector2D *trans) {
  self->setPersistentTranslation(*trans);
}

//  QQuickDragHandler::SnapMode QQuickDragHandler::snapMode() const
extern "C" Q_DECL_EXPORT
QQuickDragHandler::SnapMode ritual_ZNK17QQuickDragHandler8snapModeEv(
    const QQuickDragHandler *self) {
  return self->snapMode();
}

//  void QQuickDragHandler::setSnapMode(QQuickDragHandler::SnapMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickDragHandler11setSnapModeENS_8SnapModeE(
    QQuickDragHandler *self,
    QQuickDragHandler::SnapMode mode) {
  self->setSnapMode(mode);
}

//  void QQuickDragHandler::translationChanged(QVector2D delta)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickDragHandler18translationChangedE9QVector2D(
    QQuickDragHandler *self,
    const QVector2D *delta) {
  self->translationChanged(*delta);
}

//  void QQuickDragHandler::snapModeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickDragHandler15snapModeChangedEv(
    QQuickDragHandler *self) {
  self->snapModeChanged();
}

//  bool QQuickDragHandler::wantsPointerEvent(QPointerEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QQuickDragHandler17wantsPointerEventEP13QPointerEvent(
    QQuickDragHandler *self,
    QPointerEvent *event) {
  return self->wantsPointerEvent(event);
}

//  void QQuickDragHandler::onActiveChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickDragHandler15onActiveChangedEv(
    QQuickDragHandler *self) {
  self->onActiveChanged();
}

//  void QQuickDragHandler::onGrabChanged(QQuickPointerHandler *grabber,
//      QPointingDevice::GrabTransition transition, QPointerEvent *event,
//      QEventPoint &point)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickDragHandler13onGrabChangedEP20QQuickPointerHandlerN15QPointingDevice14GrabTransitionEP13QPointerEventR11QEventPoint(
    QQuickDragHandler *self,
    QQuickPointerHandler *grabber,
    QPointingDevice::GrabTransition transition,
    QPointerEvent *event,
    QEventPoint *point) {
  self->onGrabChanged(grabber, transition, event, *point);
}

//  void QQuickDragHandler::enforceAxisConstraints(QPointF *localPos)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickDragHandler22enforceAxisConstraintsEP7QPointF(
    QQuickDragHandler *self,
    QPointF *localPos) {
  self->enforceAxisConstraints(localPos);
}

//  QPointF QQuickDragHandler::targetCentroidPosition()
extern "C" Q_DECL_EXPORT
QPointF *ritual_ZN17QQuickDragHandler22targetCentroidPositionEv(
    QQuickDragHandler *self) {
  return new QPointF(self->targetCentroidPosition());
}

//  void QQuickDragHandler::handlePointerEventImpl(QPointerEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QQuickDragHandler22handlePointerEventImplEP13QPointerEvent(
    QQuickDragHandler *self,
    QPointerEvent *event) {
  self->QQuickDragHandler::handlePointerEventImpl(event);
}

//  bool QQuickDragHandler::wantsPointerEvent(QPointerEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN17QQuickDragHandler17wantsPointerEventEP13QPointerEvent(
    QQuickDragHandler *self,
    QPointerEvent *event) {
  return static_cast<OwnQQuickDragHandler *>(self)->OwnQQuickDragHandler::wantsPointerEvent(
      event);
}

//  void QQuickDragHandler::onActiveChanged()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QQuickDragHandler15onActiveChangedEv(
    QQuickDragHandler *self) {
  static_cast<OwnQQuickDragHandler *>(self)->OwnQQuickDragHandler::onActiveChanged();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QPointF QQuickDragHandler::m_pressTargetPos
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_17QQuickDragHandler16m_pressTargetPos(
    QQuickDragHandler *self) {
  return &self->m_pressTargetPos;
}

//  writes the data member QPointF QQuickDragHandler::m_pressTargetPos
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickDragHandler16m_pressTargetPos(
    QQuickDragHandler *self,
    const QPointF *value) {
  self->m_pressTargetPos = *value;
}

//  reads the data member QQuickDragHandler::SnapMode
//      QQuickDragHandler::m_snapMode
extern "C" Q_DECL_EXPORT
QQuickDragHandler::SnapMode ritual_get_17QQuickDragHandler10m_snapMode(
    QQuickDragHandler *self) {
  return self->m_snapMode;
}

//  writes the data member QQuickDragHandler::SnapMode
//      QQuickDragHandler::m_snapMode
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickDragHandler10m_snapMode(
    QQuickDragHandler *self,
    QQuickDragHandler::SnapMode value) {
  self->m_snapMode = value;
}

//  reads the data member bool QQuickDragHandler::m_pressedInsideParent
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickDragHandler21m_pressedInsideParent(
    QQuickDragHandler *self) {
  return self->m_pressedInsideParent;
}

//  writes the data member bool QQuickDragHandler::m_pressedInsideParent
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickDragHandler21m_pressedInsideParent(
    QQuickDragHandler *self,
    bool value) {
  self->m_pressedInsideParent = value;
}

//  reads the data member bool QQuickDragHandler::m_pressedInsideTarget
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickDragHandler21m_pressedInsideTarget(
    QQuickDragHandler *self) {
  return self->m_pressedInsideTarget;
}

//  writes the data member bool QQuickDragHandler::m_pressedInsideTarget
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickDragHandler21m_pressedInsideTarget(
    QQuickDragHandler *self,
    bool value) {
  self->m_pressedInsideTarget = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QQuickDragHandler *>::QList()
extern "C" Q_DECL_EXPORT
QList<QQuickDragHandler *> *ritual_list_make_QQuickDragHandler_ptr() {
  return new QList<QQuickDragHandler *>();
}

//  void QList<QQuickDragHandler *>::append(const QQuickDragHandler * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQuickDragHandler_ptr(
    QList<QQuickDragHandler *> *self,
    QQuickDragHandler *element) {
  self->append(element);
}

//  qsizetype QList<QQuickDragHandler *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQuickDragHandler_ptr(
    const QList<QQuickDragHandler *> *self) {
  return self->size();
}

//  const QQuickDragHandler * &QList<QQuickDragHandler *>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QQuickDragHandler *ritual_list_at_QQuickDragHandler_ptr(
    const QList<QQuickDragHandler *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QQuickDragHandler *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQuickDragHandler_ptr(
    QList<QQuickDragHandler *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<QQuickDragHandler *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQuickDragHandler_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QQuickDragHandler *>>());
}

//  the QMetaSequence of QList<QQuickDragHandler *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQuickDragHandler_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQuickDragHandler *>>());
}
