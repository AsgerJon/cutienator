//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickitem_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickitem_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QQuickItemPrivate::ExtraData::ExtraData()
extern "C" Q_DECL_EXPORT
QQuickItemPrivate::ExtraData *ritual_ZN17QQuickItemPrivate9ExtraDataC1Ev() {
  return new QQuickItemPrivate::ExtraData();
}

//  QQuickItemPrivate::ExtraData::~ExtraData()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickItemPrivate9ExtraDataD1Ev(
    QQuickItemPrivate::ExtraData *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQuick/private/qquickpointerhandler_p.h>
#include <QtGui/qcursor.h>
#include <QtCore/qpoint.h>
#include <QtCore/qobject.h>
#include <QtCore/qlist.h>

//  QQuickItemPrivate::ExtraData::ExtraData(const
//      QQuickItemPrivate::ExtraData &other)
extern "C" Q_DECL_EXPORT
QQuickItemPrivate::ExtraData *ritual_ZN17QQuickItemPrivate9ExtraDataC1ERKS0_(
    const QQuickItemPrivate::ExtraData *other) {
  return new QQuickItemPrivate::ExtraData(*other);
}

//  reads the data member qreal QQuickItemPrivate::ExtraData::z
extern "C" Q_DECL_EXPORT
qreal ritual_get_17QQuickItemPrivate9ExtraData1z(
    QQuickItemPrivate::ExtraData *self) {
  return self->z;
}

//  writes the data member qreal QQuickItemPrivate::ExtraData::z
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickItemPrivate9ExtraData1z(
    QQuickItemPrivate::ExtraData *self,
    qreal value) {
  self->z = value;
}

//  reads the data member qreal QQuickItemPrivate::ExtraData::scale
extern "C" Q_DECL_EXPORT
qreal ritual_get_17QQuickItemPrivate9ExtraData5scale(
    QQuickItemPrivate::ExtraData *self) {
  return self->scale;
}

//  writes the data member qreal QQuickItemPrivate::ExtraData::scale
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickItemPrivate9ExtraData5scale(
    QQuickItemPrivate::ExtraData *self,
    qreal value) {
  self->scale = value;
}

//  reads the data member qreal QQuickItemPrivate::ExtraData::rotation
extern "C" Q_DECL_EXPORT
qreal ritual_get_17QQuickItemPrivate9ExtraData8rotation(
    QQuickItemPrivate::ExtraData *self) {
  return self->rotation;
}

//  writes the data member qreal QQuickItemPrivate::ExtraData::rotation
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickItemPrivate9ExtraData8rotation(
    QQuickItemPrivate::ExtraData *self,
    qreal value) {
  self->rotation = value;
}

//  reads the data member qreal QQuickItemPrivate::ExtraData::opacity
extern "C" Q_DECL_EXPORT
qreal ritual_get_17QQuickItemPrivate9ExtraData7opacity(
    QQuickItemPrivate::ExtraData *self) {
  return self->opacity;
}

//  writes the data member qreal QQuickItemPrivate::ExtraData::opacity
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickItemPrivate9ExtraData7opacity(
    QQuickItemPrivate::ExtraData *self,
    qreal value) {
  self->opacity = value;
}

//  reads the data member qreal
//      QQuickItemPrivate::ExtraData::biggestPointerHandlerMarginCache
extern "C" Q_DECL_EXPORT
qreal ritual_get_17QQuickItemPrivate9ExtraData32biggestPointerHandlerMarginCache(
    QQuickItemPrivate::ExtraData *self) {
  return self->biggestPointerHandlerMarginCache;
}

//  writes the data member qreal
//      QQuickItemPrivate::ExtraData::biggestPointerHandlerMarginCache
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickItemPrivate9ExtraData32biggestPointerHandlerMarginCache(
    QQuickItemPrivate::ExtraData *self,
    qreal value) {
  self->biggestPointerHandlerMarginCache = value;
}

//  reads the data member QQuickContents *
//      QQuickItemPrivate::ExtraData::contents
extern "C" Q_DECL_EXPORT
QQuickContents *ritual_get_17QQuickItemPrivate9ExtraData8contents(
    QQuickItemPrivate::ExtraData *self) {
  return self->contents;
}

//  writes the data member QQuickContents *
//      QQuickItemPrivate::ExtraData::contents
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickItemPrivate9ExtraData8contents(
    QQuickItemPrivate::ExtraData *self,
    QQuickContents *value) {
  self->contents = value;
}

//  reads the data member QQuickScreenAttached *
//      QQuickItemPrivate::ExtraData::screenAttached
extern "C" Q_DECL_EXPORT
QQuickScreenAttached *ritual_get_17QQuickItemPrivate9ExtraData14screenAttached(
    QQuickItemPrivate::ExtraData *self) {
  return self->screenAttached;
}

//  writes the data member QQuickScreenAttached *
//      QQuickItemPrivate::ExtraData::screenAttached
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickItemPrivate9ExtraData14screenAttached(
    QQuickItemPrivate::ExtraData *self,
    QQuickScreenAttached *value) {
  self->screenAttached = value;
}

//  reads the data member QQuickLayoutMirroringAttached *
//      QQuickItemPrivate::ExtraData::layoutDirectionAttached
extern "C" Q_DECL_EXPORT
QQuickLayoutMirroringAttached *ritual_get_17QQuickItemPrivate9ExtraData23layoutDirectionAttached(
    QQuickItemPrivate::ExtraData *self) {
  return self->layoutDirectionAttached;
}

//  writes the data member QQuickLayoutMirroringAttached *
//      QQuickItemPrivate::ExtraData::layoutDirectionAttached
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickItemPrivate9ExtraData23layoutDirectionAttached(
    QQuickItemPrivate::ExtraData *self,
    QQuickLayoutMirroringAttached *value) {
  self->layoutDirectionAttached = value;
}

//  reads the data member QQuickEnterKeyAttached *
//      QQuickItemPrivate::ExtraData::enterKeyAttached
extern "C" Q_DECL_EXPORT
QQuickEnterKeyAttached *ritual_get_17QQuickItemPrivate9ExtraData16enterKeyAttached(
    QQuickItemPrivate::ExtraData *self) {
  return self->enterKeyAttached;
}

//  writes the data member QQuickEnterKeyAttached *
//      QQuickItemPrivate::ExtraData::enterKeyAttached
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickItemPrivate9ExtraData16enterKeyAttached(
    QQuickItemPrivate::ExtraData *self,
    QQuickEnterKeyAttached *value) {
  self->enterKeyAttached = value;
}

//  reads the data member QQuickItemKeyFilter *
//      QQuickItemPrivate::ExtraData::keyHandler
extern "C" Q_DECL_EXPORT
QQuickItemKeyFilter *ritual_get_17QQuickItemPrivate9ExtraData10keyHandler(
    QQuickItemPrivate::ExtraData *self) {
  return self->keyHandler;
}

//  writes the data member QQuickItemKeyFilter *
//      QQuickItemPrivate::ExtraData::keyHandler
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickItemPrivate9ExtraData10keyHandler(
    QQuickItemPrivate::ExtraData *self,
    QQuickItemKeyFilter *value) {
  self->keyHandler = value;
}

//  reads the data member QList<QQuickPointerHandler *>
//      QQuickItemPrivate::ExtraData::pointerHandlers
extern "C" Q_DECL_EXPORT
QList<QQuickPointerHandler *> *ritual_get_17QQuickItemPrivate9ExtraData15pointerHandlers(
    QQuickItemPrivate::ExtraData *self) {
  return &self->pointerHandlers;
}

//  writes the data member QList<QQuickPointerHandler *>
//      QQuickItemPrivate::ExtraData::pointerHandlers
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickItemPrivate9ExtraData15pointerHandlers(
    QQuickItemPrivate::ExtraData *self,
    const QList<QQuickPointerHandler *> *value) {
  self->pointerHandlers = *value;
}

//  reads the data member QObject * QQuickItemPrivate::ExtraData::contextMenu
extern "C" Q_DECL_EXPORT
QObject *ritual_get_17QQuickItemPrivate9ExtraData11contextMenu(
    QQuickItemPrivate::ExtraData *self) {
  return self->contextMenu;
}

//  writes the data member QObject *
//      QQuickItemPrivate::ExtraData::contextMenu
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickItemPrivate9ExtraData11contextMenu(
    QQuickItemPrivate::ExtraData *self,
    QObject *value) {
  self->contextMenu = value;
}

#if QT_CONFIG(quick_shadereffect)
//  reads the data member QQuickItemLayer *
//      QQuickItemPrivate::ExtraData::layer
extern "C" Q_DECL_EXPORT
QQuickItemLayer *ritual_get_17QQuickItemPrivate9ExtraData5layer(
    QQuickItemPrivate::ExtraData *self) {
  return self->layer;
}
#endif  // QT_CONFIG(quick_shadereffect)

#if QT_CONFIG(quick_shadereffect)
//  writes the data member QQuickItemLayer *
//      QQuickItemPrivate::ExtraData::layer
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickItemPrivate9ExtraData5layer(
    QQuickItemPrivate::ExtraData *self,
    QQuickItemLayer *value) {
  self->layer = value;
}
#endif  // QT_CONFIG(quick_shadereffect)

#if QT_CONFIG(cursor)
//  reads the data member QCursor QQuickItemPrivate::ExtraData::cursor
extern "C" Q_DECL_EXPORT
QCursor *ritual_get_17QQuickItemPrivate9ExtraData6cursor(
    QQuickItemPrivate::ExtraData *self) {
  return &self->cursor;
}
#endif  // QT_CONFIG(cursor)

#if QT_CONFIG(cursor)
//  writes the data member QCursor QQuickItemPrivate::ExtraData::cursor
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickItemPrivate9ExtraData6cursor(
    QQuickItemPrivate::ExtraData *self,
    const QCursor *value) {
  self->cursor = *value;
}
#endif  // QT_CONFIG(cursor)

//  reads the data member QPointF
//      QQuickItemPrivate::ExtraData::userTransformOriginPoint
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_17QQuickItemPrivate9ExtraData24userTransformOriginPoint(
    QQuickItemPrivate::ExtraData *self) {
  return &self->userTransformOriginPoint;
}

//  writes the data member QPointF
//      QQuickItemPrivate::ExtraData::userTransformOriginPoint
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickItemPrivate9ExtraData24userTransformOriginPoint(
    QQuickItemPrivate::ExtraData *self,
    const QPointF *value) {
  self->userTransformOriginPoint = *value;
}

//  reads the data member int QQuickItemPrivate::ExtraData::effectRefCount
extern "C" Q_DECL_EXPORT
int ritual_get_17QQuickItemPrivate9ExtraData14effectRefCount(
    QQuickItemPrivate::ExtraData *self) {
  return self->effectRefCount;
}

//  writes the data member int QQuickItemPrivate::ExtraData::effectRefCount
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickItemPrivate9ExtraData14effectRefCount(
    QQuickItemPrivate::ExtraData *self,
    int value) {
  self->effectRefCount = value;
}

//  reads the data member int QQuickItemPrivate::ExtraData::hideRefCount
extern "C" Q_DECL_EXPORT
int ritual_get_17QQuickItemPrivate9ExtraData12hideRefCount(
    QQuickItemPrivate::ExtraData *self) {
  return self->hideRefCount;
}

//  writes the data member int QQuickItemPrivate::ExtraData::hideRefCount
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickItemPrivate9ExtraData12hideRefCount(
    QQuickItemPrivate::ExtraData *self,
    int value) {
  self->hideRefCount = value;
}

//  reads the data member int
//      QQuickItemPrivate::ExtraData::recursiveEffectRefCount
extern "C" Q_DECL_EXPORT
int ritual_get_17QQuickItemPrivate9ExtraData23recursiveEffectRefCount(
    QQuickItemPrivate::ExtraData *self) {
  return self->recursiveEffectRefCount;
}

//  writes the data member int
//      QQuickItemPrivate::ExtraData::recursiveEffectRefCount
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickItemPrivate9ExtraData23recursiveEffectRefCount(
    QQuickItemPrivate::ExtraData *self,
    int value) {
  self->recursiveEffectRefCount = value;
}

//  reads the data member int QQuickItemPrivate::ExtraData::maskContainsIndex
extern "C" Q_DECL_EXPORT
int ritual_get_17QQuickItemPrivate9ExtraData17maskContainsIndex(
    QQuickItemPrivate::ExtraData *self) {
  return self->maskContainsIndex;
}

//  writes the data member int
//      QQuickItemPrivate::ExtraData::maskContainsIndex
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickItemPrivate9ExtraData17maskContainsIndex(
    QQuickItemPrivate::ExtraData *self,
    int value) {
  self->maskContainsIndex = value;
}

//  reads the data member QSGOpacityNode *
//      QQuickItemPrivate::ExtraData::opacityNode
extern "C" Q_DECL_EXPORT
QSGOpacityNode *ritual_get_17QQuickItemPrivate9ExtraData11opacityNode(
    QQuickItemPrivate::ExtraData *self) {
  return self->opacityNode;
}

//  writes the data member QSGOpacityNode *
//      QQuickItemPrivate::ExtraData::opacityNode
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickItemPrivate9ExtraData11opacityNode(
    QQuickItemPrivate::ExtraData *self,
    QSGOpacityNode *value) {
  self->opacityNode = value;
}

//  reads the data member QQuickDefaultClipNode *
//      QQuickItemPrivate::ExtraData::clipNode
extern "C" Q_DECL_EXPORT
QQuickDefaultClipNode *ritual_get_17QQuickItemPrivate9ExtraData8clipNode(
    QQuickItemPrivate::ExtraData *self) {
  return self->clipNode;
}

//  writes the data member QQuickDefaultClipNode *
//      QQuickItemPrivate::ExtraData::clipNode
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickItemPrivate9ExtraData8clipNode(
    QQuickItemPrivate::ExtraData *self,
    QQuickDefaultClipNode *value) {
  self->clipNode = value;
}

//  reads the data member QSGRootNode *
//      QQuickItemPrivate::ExtraData::rootNode
extern "C" Q_DECL_EXPORT
QSGRootNode *ritual_get_17QQuickItemPrivate9ExtraData8rootNode(
    QQuickItemPrivate::ExtraData *self) {
  return self->rootNode;
}

//  writes the data member QSGRootNode *
//      QQuickItemPrivate::ExtraData::rootNode
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickItemPrivate9ExtraData8rootNode(
    QQuickItemPrivate::ExtraData *self,
    QSGRootNode *value) {
  self->rootNode = value;
}

//  reads the data member QQuickDeliveryAgent *
//      QQuickItemPrivate::ExtraData::subsceneDeliveryAgent
extern "C" Q_DECL_EXPORT
QQuickDeliveryAgent *ritual_get_17QQuickItemPrivate9ExtraData21subsceneDeliveryAgent(
    QQuickItemPrivate::ExtraData *self) {
  return self->subsceneDeliveryAgent;
}

//  writes the data member QQuickDeliveryAgent *
//      QQuickItemPrivate::ExtraData::subsceneDeliveryAgent
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickItemPrivate9ExtraData21subsceneDeliveryAgent(
    QQuickItemPrivate::ExtraData *self,
    QQuickDeliveryAgent *value) {
  self->subsceneDeliveryAgent = value;
}

//  reads the data member QObjectList
//      QQuickItemPrivate::ExtraData::resourcesList
extern "C" Q_DECL_EXPORT
QList<QObject *> *ritual_get_17QQuickItemPrivate9ExtraData13resourcesList(
    QQuickItemPrivate::ExtraData *self) {
  return &self->resourcesList;
}

//  writes the data member QObjectList
//      QQuickItemPrivate::ExtraData::resourcesList
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickItemPrivate9ExtraData13resourcesList(
    QQuickItemPrivate::ExtraData *self,
    const QList<QObject *> *value) {
  self->resourcesList = *value;
}

//  reads the data member Qt::MouseButtons
//      QQuickItemPrivate::ExtraData::acceptedMouseButtons
extern "C" Q_DECL_EXPORT
int ritual_get_17QQuickItemPrivate9ExtraData20acceptedMouseButtons(
    QQuickItemPrivate::ExtraData *self) {
  return static_cast<int>(self->acceptedMouseButtons.toInt());
}

//  writes the data member Qt::MouseButtons
//      QQuickItemPrivate::ExtraData::acceptedMouseButtons
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickItemPrivate9ExtraData20acceptedMouseButtons(
    QQuickItemPrivate::ExtraData *self,
    int value) {
  self->acceptedMouseButtons = QFlags<Qt::MouseButton>::fromInt(value);
}

//  reads the data member Qt::MouseButtons
//      QQuickItemPrivate::ExtraData::acceptedMouseButtonsWithoutHandlers
extern "C" Q_DECL_EXPORT
int ritual_get_17QQuickItemPrivate9ExtraData35acceptedMouseButtonsWithoutHandlers(
    QQuickItemPrivate::ExtraData *self) {
  return static_cast<int>(self->acceptedMouseButtonsWithoutHandlers.toInt());
}

//  writes the data member Qt::MouseButtons
//      QQuickItemPrivate::ExtraData::acceptedMouseButtonsWithoutHandlers
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickItemPrivate9ExtraData35acceptedMouseButtonsWithoutHandlers(
    QQuickItemPrivate::ExtraData *self,
    int value) {
  self->acceptedMouseButtonsWithoutHandlers = QFlags<Qt::MouseButton>::fromInt(value);
}

//  reads the data member uint QQuickItemPrivate::ExtraData::origin
extern "C" Q_DECL_EXPORT
uint ritual_get_17QQuickItemPrivate9ExtraData6origin(
    QQuickItemPrivate::ExtraData *self) {
  return self->origin;
}

//  writes the data member uint QQuickItemPrivate::ExtraData::origin
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickItemPrivate9ExtraData6origin(
    QQuickItemPrivate::ExtraData *self,
    uint value) {
  self->origin = value;
}

//  reads the data member uint
//      QQuickItemPrivate::ExtraData::transparentForPositioner
extern "C" Q_DECL_EXPORT
uint ritual_get_17QQuickItemPrivate9ExtraData24transparentForPositioner(
    QQuickItemPrivate::ExtraData *self) {
  return self->transparentForPositioner;
}

//  writes the data member uint
//      QQuickItemPrivate::ExtraData::transparentForPositioner
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickItemPrivate9ExtraData24transparentForPositioner(
    QQuickItemPrivate::ExtraData *self,
    uint value) {
  self->transparentForPositioner = value;
}

//  reads the data member uint QQuickItemPrivate::ExtraData::mutabilityGroup
extern "C" Q_DECL_EXPORT
uint ritual_get_17QQuickItemPrivate9ExtraData15mutabilityGroup(
    QQuickItemPrivate::ExtraData *self) {
  return self->mutabilityGroup;
}

//  writes the data member uint QQuickItemPrivate::ExtraData::mutabilityGroup
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickItemPrivate9ExtraData15mutabilityGroup(
    QQuickItemPrivate::ExtraData *self,
    uint value) {
  self->mutabilityGroup = value;
}

//  reads the data member uint
//      QQuickItemPrivate::ExtraData::mutabilityGroupSet
extern "C" Q_DECL_EXPORT
uint ritual_get_17QQuickItemPrivate9ExtraData18mutabilityGroupSet(
    QQuickItemPrivate::ExtraData *self) {
  return self->mutabilityGroupSet;
}

//  writes the data member uint
//      QQuickItemPrivate::ExtraData::mutabilityGroupSet
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickItemPrivate9ExtraData18mutabilityGroupSet(
    QQuickItemPrivate::ExtraData *self,
    uint value) {
  self->mutabilityGroupSet = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  reads the data member QPointer<QObject>
//      QQuickItemPrivate::ExtraData::mask
extern "C" Q_DECL_EXPORT
QObject *ritual_get_17QQuickItemPrivate9ExtraData4mask(
    QQuickItemPrivate::ExtraData *self) {
  return (self->mask).data();
}

//  writes the data member QPointer<QObject>
//      QQuickItemPrivate::ExtraData::mask
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickItemPrivate9ExtraData4mask(
    QQuickItemPrivate::ExtraData *self,
    QObject *value) {
  self->mask = QPointer<QObject>(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickItemPrivate::ExtraData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickItemPrivate_ExtraData() {
  return new QMetaType(QMetaType::fromType<QQuickItemPrivate::ExtraData>());
}
