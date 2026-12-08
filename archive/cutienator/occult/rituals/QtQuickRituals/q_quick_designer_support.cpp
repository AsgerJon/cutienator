//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquickdesignersupport_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_designer)
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickdesignersupport_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <QtCore/qsize.h>
#include <QtGui/qimage.h>
#include <QtGui/qtransform.h>
#include <QtCore/qstring.h>
#include <QtCore/qobject.h>
#include <QtCore/qlist.h>
#include <utility>
#include <QtCore/QString>
#include <QtCore/QObject>

//  QQuickDesignerSupport::QQuickDesignerSupport()
extern "C" Q_DECL_EXPORT
QQuickDesignerSupport *ritual_ZN21QQuickDesignerSupportC1Ev() {
  return new QQuickDesignerSupport();
}

//  QQuickDesignerSupport::~QQuickDesignerSupport()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickDesignerSupportD1Ev(QQuickDesignerSupport *self) {
  delete self;
}

//  void QQuickDesignerSupport::refFromEffectItem(QQuickItem *referencedItem,
//      bool hide)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickDesignerSupport17refFromEffectItemEP10QQuickItemb(
    QQuickDesignerSupport *self,
    QQuickItem *referencedItem,
    bool hide) {
  self->refFromEffectItem(referencedItem, hide);
}

//  void QQuickDesignerSupport::derefFromEffectItem(QQuickItem
//      *referencedItem, bool unhide)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickDesignerSupport19derefFromEffectItemEP10QQuickItemb(
    QQuickDesignerSupport *self,
    QQuickItem *referencedItem,
    bool unhide) {
  self->derefFromEffectItem(referencedItem, unhide);
}

//  QImage QQuickDesignerSupport::renderImageForItem(QQuickItem
//      *referencedItem, const QRectF &boundingRect, const QSize &imageSize)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN21QQuickDesignerSupport18renderImageForItemEP10QQuickItemRK6QRectFRK5QSize(
    QQuickDesignerSupport *self,
    QQuickItem *referencedItem,
    const QRectF *boundingRect,
    const QSize *imageSize) {
  return new QImage(
      self->renderImageForItem(
          referencedItem,
          *boundingRect,
          *imageSize));
}

//  bool QQuickDesignerSupport::isDirty(QQuickItem *referencedItem, DirtyType
//      dirtyType)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QQuickDesignerSupport7isDirtyEP10QQuickItemNS_9DirtyTypeE(
    QQuickItem *referencedItem,
    QQuickDesignerSupport::DirtyType dirtyType) {
  return QQuickDesignerSupport::isDirty(referencedItem, dirtyType);
}

//  void QQuickDesignerSupport::addDirty(QQuickItem *referencedItem,
//      DirtyType dirtyType)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickDesignerSupport8addDirtyEP10QQuickItemNS_9DirtyTypeE(
    QQuickItem *referencedItem,
    QQuickDesignerSupport::DirtyType dirtyType) {
  QQuickDesignerSupport::addDirty(referencedItem, dirtyType);
}

//  void QQuickDesignerSupport::resetDirty(QQuickItem *referencedItem)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickDesignerSupport10resetDirtyEP10QQuickItem(
    QQuickItem *referencedItem) {
  QQuickDesignerSupport::resetDirty(referencedItem);
}

//  QTransform QQuickDesignerSupport::windowTransform(QQuickItem
//      *referencedItem)
extern "C" Q_DECL_EXPORT
QTransform *ritual_ZN21QQuickDesignerSupport15windowTransformEP10QQuickItem(
    QQuickItem *referencedItem) {
  return new QTransform(
      QQuickDesignerSupport::windowTransform(
          referencedItem));
}

//  QTransform QQuickDesignerSupport::parentTransform(QQuickItem
//      *referencedItem)
extern "C" Q_DECL_EXPORT
QTransform *ritual_ZN21QQuickDesignerSupport15parentTransformEP10QQuickItem(
    QQuickItem *referencedItem) {
  return new QTransform(
      QQuickDesignerSupport::parentTransform(
          referencedItem));
}

//  bool QQuickDesignerSupport::isAnchoredTo(QQuickItem *fromItem, QQuickItem
//      *toItem)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QQuickDesignerSupport12isAnchoredToEP10QQuickItemS1_(
    QQuickItem *fromItem,
    QQuickItem *toItem) {
  return QQuickDesignerSupport::isAnchoredTo(fromItem, toItem);
}

//  bool QQuickDesignerSupport::areChildrenAnchoredTo(QQuickItem *fromItem,
//      QQuickItem *toItem)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QQuickDesignerSupport21areChildrenAnchoredToEP10QQuickItemS1_(
    QQuickItem *fromItem,
    QQuickItem *toItem) {
  return QQuickDesignerSupport::areChildrenAnchoredTo(fromItem, toItem);
}

//  bool QQuickDesignerSupport::hasAnchor(QQuickItem *item, const QString
//      &name)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QQuickDesignerSupport9hasAnchorEP10QQuickItemRK7QString(
    QQuickItem *item,
    const QString *name) {
  return QQuickDesignerSupport::hasAnchor(item, *name);
}

//  QQuickItem *QQuickDesignerSupport::anchorFillTargetItem(QQuickItem *item)
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_ZN21QQuickDesignerSupport20anchorFillTargetItemEP10QQuickItem(
    QQuickItem *item) {
  return QQuickDesignerSupport::anchorFillTargetItem(item);
}

//  QQuickItem *QQuickDesignerSupport::anchorCenterInTargetItem(QQuickItem
//      *item)
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_ZN21QQuickDesignerSupport24anchorCenterInTargetItemEP10QQuickItem(
    QQuickItem *item) {
  return QQuickDesignerSupport::anchorCenterInTargetItem(item);
}

//  std::pair<QString, QObject *>
//      QQuickDesignerSupport::anchorLineTarget(QQuickItem *item, const
//      QString &name, QQmlContext *context)
extern "C" Q_DECL_EXPORT
std::pair<QString, QObject *> *ritual_ZN21QQuickDesignerSupport16anchorLineTargetEP10QQuickItemRK7QStringP11QQmlContext(
    QQuickItem *item,
    const QString *name,
    QQmlContext *context) {
  return new std::pair<QString, QObject *>(
      QQuickDesignerSupport::anchorLineTarget(
          item,
          *name,
          context));
}

//  void QQuickDesignerSupport::resetAnchor(QQuickItem *item, const QString
//      &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickDesignerSupport11resetAnchorEP10QQuickItemRK7QString(
    QQuickItem *item,
    const QString *name) {
  QQuickDesignerSupport::resetAnchor(item, *name);
}

//  void QQuickDesignerSupport::emitComponentCompleteSignalForAttachedPropert
//      y(QObject *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickDesignerSupport46emitComponentCompleteSignalForAttachedPropertyEP7QObject(
    QObject *item) {
  QQuickDesignerSupport::emitComponentCompleteSignalForAttachedProperty(
      item);
}

//  QList<QObject *> QQuickDesignerSupport::statesForItem(QQuickItem *item)
extern "C" Q_DECL_EXPORT
QList<QObject *> *ritual_ZN21QQuickDesignerSupport13statesForItemEP10QQuickItem(
    QQuickItem *item) {
  return new QList<QObject *>(QQuickDesignerSupport::statesForItem(item));
}

//  bool QQuickDesignerSupport::isComponentComplete(QQuickItem *item)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QQuickDesignerSupport19isComponentCompleteEP10QQuickItem(
    QQuickItem *item) {
  return QQuickDesignerSupport::isComponentComplete(item);
}

//  int QQuickDesignerSupport::borderWidth(QQuickItem *item)
extern "C" Q_DECL_EXPORT
int ritual_ZN21QQuickDesignerSupport11borderWidthEP10QQuickItem(
    QQuickItem *item) {
  return QQuickDesignerSupport::borderWidth(item);
}

//  void QQuickDesignerSupport::refreshExpressions(QQmlContext *context)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickDesignerSupport18refreshExpressionsEP11QQmlContext(
    QQmlContext *context) {
  QQuickDesignerSupport::refreshExpressions(context);
}

//  void QQuickDesignerSupport::setRootItem(QQuickView *view, QQuickItem
//      *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickDesignerSupport11setRootItemEP10QQuickViewP10QQuickItem(
    QQuickView *view,
    QQuickItem *item) {
  QQuickDesignerSupport::setRootItem(view, item);
}

//  bool QQuickDesignerSupport::isValidWidth(QQuickItem *item)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QQuickDesignerSupport12isValidWidthEP10QQuickItem(
    QQuickItem *item) {
  return QQuickDesignerSupport::isValidWidth(item);
}

//  bool QQuickDesignerSupport::isValidHeight(QQuickItem *item)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QQuickDesignerSupport13isValidHeightEP10QQuickItem(
    QQuickItem *item) {
  return QQuickDesignerSupport::isValidHeight(item);
}

//  void QQuickDesignerSupport::updateDirtyNode(QQuickItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickDesignerSupport15updateDirtyNodeEP10QQuickItem(
    QQuickItem *item) {
  QQuickDesignerSupport::updateDirtyNode(item);
}

//  void QQuickDesignerSupport::activateDesignerMode()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickDesignerSupport20activateDesignerModeEv() {
  QQuickDesignerSupport::activateDesignerMode();
}

//  void QQuickDesignerSupport::disableComponentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickDesignerSupport24disableComponentCompleteEv() {
  QQuickDesignerSupport::disableComponentComplete();
}

//  void QQuickDesignerSupport::enableComponentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickDesignerSupport23enableComponentCompleteEv() {
  QQuickDesignerSupport::enableComponentComplete();
}

//  void QQuickDesignerSupport::polishItems(QQuickWindow *window)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickDesignerSupport11polishItemsEP12QQuickWindow(
    QQuickWindow *window) {
  QQuickDesignerSupport::polishItems(window);
}

//  a std::pair<QString, QObject *> a ritual of QQuickDesignerSupport gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQuickDesignerSupport__std_pair_QString_QObject(
    std::pair<QString, QObject *> *self) {
  delete self;
}

#endif  // QT_CONFIG(quick_designer)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_designer)

//  QQuickDesignerSupport::QQuickDesignerSupport(const QQuickDesignerSupport
//      &other)
extern "C" Q_DECL_EXPORT
QQuickDesignerSupport *ritual_ZN21QQuickDesignerSupportC1ERKS_(
    const QQuickDesignerSupport *other) {
  return new QQuickDesignerSupport(*other);
}

#endif  // QT_CONFIG(quick_designer)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQuick/qquickitem.h>
#include <QtQuick/private/qsgadaptationlayer_p.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if QT_CONFIG(quick_designer)

//  reads the data member QHash<QQuickItem *, QSGLayer *>
//      QQuickDesignerSupport::m_itemTextureHash
extern "C" Q_DECL_EXPORT
QHash<QQuickItem *, QSGLayer *> *ritual_get_21QQuickDesignerSupport17m_itemTextureHash(
    QQuickDesignerSupport *self) {
  return &self->m_itemTextureHash;
}

//  writes the data member QHash<QQuickItem *, QSGLayer *>
//      QQuickDesignerSupport::m_itemTextureHash
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickDesignerSupport17m_itemTextureHash(
    QQuickDesignerSupport *self,
    const QHash<QQuickItem *, QSGLayer *> *value) {
  self->m_itemTextureHash = *value;
}

#endif  // QT_CONFIG(quick_designer)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(quick_designer)

//  the QMetaType of QQuickDesignerSupport, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickDesignerSupport() {
  return new QMetaType(QMetaType::fromType<QQuickDesignerSupport>());
}

#endif  // QT_CONFIG(quick_designer)
