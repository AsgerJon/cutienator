//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquicktext_p_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquicktext_p.h>
#include <QtQuick/private/qquicktext_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#include <QtGui/qtextlayout.h>
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#include <cstring>
#include <QtCore/QList>

//  A QQuickTextPrivate that Python can take functions over in. Every QQuickTextPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickTextPrivateCall0)(const void *, int *);
typedef bool (*CuteQQuickTextPrivateCall1)(const void *, QQuickItem *, int *);
typedef qreal (*CuteQQuickTextPrivateCall2)(const void *, int *);
typedef qreal (*CuteQQuickTextPrivateCall3)(const void *, int *);
typedef void (*CuteQQuickTextPrivateCall4)(const void *, QQuickPointerHandler *, int *);
typedef void (*CuteQQuickTextPrivateCall5)(const void *, QQuickPointerHandler *, int *);
typedef void * (*CuteQQuickTextPrivateCall6)(const void *, const QMetaObject *, int *);
typedef void (*CuteQQuickTextPrivateCall7)(const void *, QQuickItem *, bool, int *);
typedef bool (*CuteQQuickTextPrivateCall8)(const void *, int, int *);
typedef void (*CuteQQuickTextPrivateCall9)(const void *, int *);
typedef void (*CuteQQuickTextPrivateCall10)(const void *, int *);
#if QT_CONFIG(accessibility)
typedef int (*CuteQQuickTextPrivateCall11)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
typedef bool (*CuteQQuickTextPrivateCall12)(const void *, QPointerEvent *, bool, int *);
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef bool (*CuteQQuickTextPrivateCall13)(const void *, QContextMenuEvent *, int *);
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef void (*CuteQQuickTextPrivateCall14)(const void *, bool, int *);
typedef void * (*CuteQQuickTextPrivateCall15)(const void *, int *);
typedef void (*CuteQQuickTextPrivateCall16)(const void *, int *);
typedef void (*CuteQQuickTextPrivateCall17)(const void *, int, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickTextPrivateCall18)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickTextPrivate : public QQuickTextPrivate {
public:
  using QQuickTextPrivate::QQuickTextPrivate;
  void *taken[19] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate12mirrorChangeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate16transformChangedEP10QQuickItem")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate16getImplicitWidthEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate17getImplicitHeightEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate17addPointerHandlerEP20QQuickPointerHandler")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate20removePointerHandlerEP20QQuickPointerHandler")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate33attachedPropertyPropagator_parentEPK11QMetaObject")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate25registerAsContainmentMaskEP10QQuickItemb")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate24setLastFocusChangeReasonEN2Qt11FocusReasonE")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate20implicitWidthChangedEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate21implicitHeightChangedEv")) {
      taken[10] = call;
      return true;
    }
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate14accessibleRoleEv")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate18handlePointerEventEP13QPointerEventb")) {
      taken[12] = call;
      return true;
    }
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate22handleContextMenuEventEP17QContextMenuEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate10setVisibleEb")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate19createTransformNodeEv")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate12updatePolishEv")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate12dumpItemTreeEi")) {
      taken[17] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[18] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void QQuickTextPrivate::mirrorChange()
  void mirrorChange() override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickTextPrivateCall0 call = reinterpret_cast<CuteQQuickTextPrivateCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickTextPrivate::mirrorChange();
  }

  //  bool QQuickTextPrivate::transformChanged(QQuickItem *transformedItem)
  bool transformChanged(QQuickItem *transformedItem) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickTextPrivateCall1 call = reinterpret_cast<CuteQQuickTextPrivateCall1>(taken[1]);
      bool given = call(this, transformedItem, &handled);
      if (handled) return given;
    }
    return QQuickTextPrivate::transformChanged(transformedItem);
  }

  //  qreal QQuickTextPrivate::getImplicitWidth() const
  qreal getImplicitWidth() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickTextPrivateCall2 call = reinterpret_cast<CuteQQuickTextPrivateCall2>(taken[2]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return QQuickTextPrivate::getImplicitWidth();
  }

  //  qreal QQuickTextPrivate::getImplicitHeight() const
  qreal getImplicitHeight() const override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuickTextPrivateCall3 call = reinterpret_cast<CuteQQuickTextPrivateCall3>(taken[3]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return QQuickTextPrivate::getImplicitHeight();
  }

  //  void QQuickItemPrivate::addPointerHandler(QQuickPointerHandler *h)
  void addPointerHandler(QQuickPointerHandler *h) override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuickTextPrivateCall4 call = reinterpret_cast<CuteQQuickTextPrivateCall4>(taken[4]);
      call(this, h, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::addPointerHandler(h);
  }

  //  void QQuickItemPrivate::removePointerHandler(QQuickPointerHandler *h)
  void removePointerHandler(QQuickPointerHandler *h) override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuickTextPrivateCall5 call = reinterpret_cast<CuteQQuickTextPrivateCall5>(taken[5]);
      call(this, h, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::removePointerHandler(h);
  }

  //  QtPrivate::QQuickAttachedPropertyPropagator
  //      *QQuickItemPrivate::attachedPropertyPropagator_parent(const
  //      QMetaObject *attachedType)
  QtPrivate::QQuickAttachedPropertyPropagator *attachedPropertyPropagator_parent(
      const QMetaObject *attachedType) override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuickTextPrivateCall6 call = reinterpret_cast<CuteQQuickTextPrivateCall6>(taken[6]);
      void * given = call(this, attachedType, &handled);
      if (handled) return static_cast<QtPrivate::QQuickAttachedPropertyPropagator *>(given);
    }
    return QQuickItemPrivate::attachedPropertyPropagator_parent(attachedType);
  }

  //  void QQuickItemPrivate::registerAsContainmentMask(QQuickItem *a0,
  //      bool a1)
  void registerAsContainmentMask(QQuickItem *a0, bool a1) override {
    if (taken[7]) {
      int handled = 0;
      CuteQQuickTextPrivateCall7 call = reinterpret_cast<CuteQQuickTextPrivateCall7>(taken[7]);
      call(this, a0, a1, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::registerAsContainmentMask(a0, a1);
  }

  //  bool QQuickItemPrivate::setLastFocusChangeReason(Qt::FocusReason
  //      reason)
  bool setLastFocusChangeReason(Qt::FocusReason reason) override {
    if (taken[8]) {
      int handled = 0;
      CuteQQuickTextPrivateCall8 call = reinterpret_cast<CuteQQuickTextPrivateCall8>(taken[8]);
      bool given = call(this, static_cast<int>(reason), &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::setLastFocusChangeReason(reason);
  }

  //  void QQuickItemPrivate::implicitWidthChanged()
  void implicitWidthChanged() override {
    if (taken[9]) {
      int handled = 0;
      CuteQQuickTextPrivateCall9 call = reinterpret_cast<CuteQQuickTextPrivateCall9>(taken[9]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::implicitWidthChanged();
  }

  //  void QQuickItemPrivate::implicitHeightChanged()
  void implicitHeightChanged() override {
    if (taken[10]) {
      int handled = 0;
      CuteQQuickTextPrivateCall10 call = reinterpret_cast<CuteQQuickTextPrivateCall10>(taken[10]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::implicitHeightChanged();
  }

#if QT_CONFIG(accessibility)
  //  QAccessible::Role QQuickItemPrivate::accessibleRole() const
  QAccessible::Role accessibleRole() const override {
    if (taken[11]) {
      int handled = 0;
      CuteQQuickTextPrivateCall11 call = reinterpret_cast<CuteQQuickTextPrivateCall11>(taken[11]);
      int given = call(this, &handled);
      if (handled) return static_cast<QAccessible::Role>(given);
    }
    return QQuickItemPrivate::accessibleRole();
  }
#endif  // QT_CONFIG(accessibility)

  //  bool QQuickItemPrivate::handlePointerEvent(QPointerEvent *a0, bool
  //      avoidGrabbers)
  bool handlePointerEvent(QPointerEvent *a0, bool avoidGrabbers) override {
    if (taken[12]) {
      int handled = 0;
      CuteQQuickTextPrivateCall12 call = reinterpret_cast<CuteQQuickTextPrivateCall12>(taken[12]);
      bool given = call(this, a0, avoidGrabbers, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::handlePointerEvent(a0, avoidGrabbers);
  }

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
  //  bool QQuickItemPrivate::handleContextMenuEvent(QContextMenuEvent
  //      *event)
  bool handleContextMenuEvent(QContextMenuEvent *event) override {
    if (taken[13]) {
      int handled = 0;
      CuteQQuickTextPrivateCall13 call = reinterpret_cast<CuteQQuickTextPrivateCall13>(taken[13]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::handleContextMenuEvent(event);
  }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

  //  void QQuickItemPrivate::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[14]) {
      int handled = 0;
      CuteQQuickTextPrivateCall14 call = reinterpret_cast<CuteQQuickTextPrivateCall14>(taken[14]);
      call(this, visible, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::setVisible(visible);
  }

  //  QSGTransformNode *QQuickItemPrivate::createTransformNode()
  QSGTransformNode *createTransformNode() override {
    if (taken[15]) {
      int handled = 0;
      CuteQQuickTextPrivateCall15 call = reinterpret_cast<CuteQQuickTextPrivateCall15>(taken[15]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QSGTransformNode *>(given);
    }
    return QQuickItemPrivate::createTransformNode();
  }

  //  void QQuickItemPrivate::updatePolish()
  void updatePolish() override {
    if (taken[16]) {
      int handled = 0;
      CuteQQuickTextPrivateCall16 call = reinterpret_cast<CuteQQuickTextPrivateCall16>(taken[16]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::updatePolish();
  }

  //  void QQuickItemPrivate::dumpItemTree(int indent) const
  void dumpItemTree(int indent) const override {
    if (taken[17]) {
      int handled = 0;
      CuteQQuickTextPrivateCall17 call = reinterpret_cast<CuteQQuickTextPrivateCall17>(taken[17]);
      call(this, indent, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::dumpItemTree(indent);
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[18]) {
      int handled = 0;
      CuteQQuickTextPrivateCall18 call = reinterpret_cast<CuteQQuickTextPrivateCall18>(taken[18]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickText *QQuickTextPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickText *ritual_ZN17QQuickTextPrivate6q_funcEv(QQuickTextPrivate *self) {
  return self->q_func();
}

//  const QQuickText *QQuickTextPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickText *ritual_ZNK17QQuickTextPrivate6q_funcEv(
    const QQuickTextPrivate *self) {
  return self->q_func();
}

//  QQuickTextPrivate::QQuickTextPrivate()
extern "C" Q_DECL_EXPORT
QQuickTextPrivate *ritual_ZN17QQuickTextPrivateC1Ev() {
  return new CuteQQuickTextPrivate();
}

//  QQuickTextPrivate::~QQuickTextPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickTextPrivateD1Ev(QQuickTextPrivate *self) {
  delete self;
}

//  void QQuickTextPrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickTextPrivate4initEv(QQuickTextPrivate *self) {
  self->init();
}

//  void QQuickTextPrivate::updateBaseline(qreal baseline, qreal dy)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickTextPrivate14updateBaselineEdd(
    QQuickTextPrivate *self,
    qreal baseline,
    qreal dy) {
  self->updateBaseline(baseline, dy);
}

//  void QQuickTextPrivate::updateSize()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickTextPrivate10updateSizeEv(QQuickTextPrivate *self) {
  self->updateSize();
}

//  void QQuickTextPrivate::signalSizeChange(const QSizeF &previousSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickTextPrivate16signalSizeChangeERK6QSizeF(
    QQuickTextPrivate *self,
    const QSizeF *previousSize) {
  self->signalSizeChange(*previousSize);
}

//  void QQuickTextPrivate::updateLayout()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickTextPrivate12updateLayoutEv(QQuickTextPrivate *self) {
  self->updateLayout();
}

//  bool QQuickTextPrivate::determineHorizontalAlignment()
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QQuickTextPrivate28determineHorizontalAlignmentEv(
    QQuickTextPrivate *self) {
  return self->determineHorizontalAlignment();
}

//  bool QQuickTextPrivate::setHAlign(QQuickText::HAlignment a0, bool
//      forceAlign)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QQuickTextPrivate9setHAlignEN10QQuickText10HAlignmentEb(
    QQuickTextPrivate *self,
    QQuickText::HAlignment a0,
    bool forceAlign) {
  return self->setHAlign(a0, forceAlign);
}

//  void QQuickTextPrivate::mirrorChange()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickTextPrivate12mirrorChangeEv(QQuickTextPrivate *self) {
  self->mirrorChange();
}

//  bool QQuickTextPrivate::isLineLaidOutConnected()
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QQuickTextPrivate22isLineLaidOutConnectedEv(
    QQuickTextPrivate *self) {
  return self->isLineLaidOutConnected();
}

//  void QQuickTextPrivate::setLineGeometry(QTextLine &line, qreal lineWidth,
//      qreal &height)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickTextPrivate15setLineGeometryER9QTextLinedRd(
    QQuickTextPrivate *self,
    QTextLine *line,
    qreal lineWidth,
    qreal *height) {
  self->setLineGeometry(*line, lineWidth, *height);
}

//  void QQuickTextPrivate::positionInlineImages(const QTextLine &line, const
//      QList<QTextLayout::FormatRange> &formats)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickTextPrivate20positionInlineImagesERK9QTextLineRK5QListIN11QTextLayout11FormatRangeEE(
    QQuickTextPrivate *self,
    const QTextLine *line,
    const QList<QTextLayout::FormatRange> *formats) {
  self->positionInlineImages(*line, *formats);
}

//  int QQuickTextPrivate::lineHeightOffset() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QQuickTextPrivate16lineHeightOffsetEv(
    const QQuickTextPrivate *self) {
  return self->lineHeightOffset();
}

//  QString QQuickTextPrivate::elidedText(qreal lineWidth, const QTextLine
//      &line) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QQuickTextPrivate10elidedTextEdRK9QTextLine(
    const QQuickTextPrivate *self,
    qreal lineWidth,
    const QTextLine *line) {
  return new QString(self->elidedText(lineWidth, *line));
}

//  void QQuickTextPrivate::elideFormats(int start, int length, int offset,
//      QList<QTextLayout::FormatRange> *elidedFormats)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickTextPrivate12elideFormatsEiiiP5QListIN11QTextLayout11FormatRangeEE(
    QQuickTextPrivate *self,
    int start,
    int length,
    int offset,
    QList<QTextLayout::FormatRange> *elidedFormats) {
  self->elideFormats(start, length, offset, elidedFormats);
}

//  void QQuickTextPrivate::clearFormats()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickTextPrivate12clearFormatsEv(QQuickTextPrivate *self) {
  self->clearFormats();
}

//  void QQuickTextPrivate::processHoverEvent(QHoverEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickTextPrivate17processHoverEventEP11QHoverEvent(
    QQuickTextPrivate *self,
    QHoverEvent *event) {
  self->processHoverEvent(event);
}

//  bool QQuickTextPrivate::transformChanged(QQuickItem *transformedItem)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QQuickTextPrivate16transformChangedEP10QQuickItem(
    QQuickTextPrivate *self,
    QQuickItem *transformedItem) {
  return self->transformChanged(transformedItem);
}

//  qreal QQuickTextPrivate::getImplicitWidth() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK17QQuickTextPrivate16getImplicitWidthEv(
    const QQuickTextPrivate *self) {
  return self->getImplicitWidth();
}

//  qreal QQuickTextPrivate::getImplicitHeight() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK17QQuickTextPrivate17getImplicitHeightEv(
    const QQuickTextPrivate *self) {
  return self->getImplicitHeight();
}

//  qreal QQuickTextPrivate::availableWidth() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK17QQuickTextPrivate14availableWidthEv(
    const QQuickTextPrivate *self) {
  return self->availableWidth();
}

//  qreal QQuickTextPrivate::availableHeight() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK17QQuickTextPrivate15availableHeightEv(
    const QQuickTextPrivate *self) {
  return self->availableHeight();
}

//  qreal QQuickTextPrivate::padding() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK17QQuickTextPrivate7paddingEv(
    const QQuickTextPrivate *self) {
  return self->padding();
}

//  void QQuickTextPrivate::setTopPadding(qreal value, bool reset)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickTextPrivate13setTopPaddingEdb(
    QQuickTextPrivate *self,
    qreal value,
    bool reset) {
  self->setTopPadding(value, reset);
}

//  void QQuickTextPrivate::setLeftPadding(qreal value, bool reset)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickTextPrivate14setLeftPaddingEdb(
    QQuickTextPrivate *self,
    qreal value,
    bool reset) {
  self->setLeftPadding(value, reset);
}

//  void QQuickTextPrivate::setRightPadding(qreal value, bool reset)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickTextPrivate15setRightPaddingEdb(
    QQuickTextPrivate *self,
    qreal value,
    bool reset) {
  self->setRightPadding(value, reset);
}

//  void QQuickTextPrivate::setBottomPadding(qreal value, bool reset)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickTextPrivate16setBottomPaddingEdb(
    QQuickTextPrivate *self,
    qreal value,
    bool reset) {
  self->setBottomPadding(value, reset);
}

//  void QQuickTextPrivate::ensureDoc()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickTextPrivate9ensureDocEv(QQuickTextPrivate *self) {
  self->ensureDoc();
}

//  void QQuickTextPrivate::updateDocumentText()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickTextPrivate18updateDocumentTextEv(
    QQuickTextPrivate *self) {
  self->updateDocumentText();
}

//  QRectF QQuickTextPrivate::setupTextLayout(qreal *const baseline)
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZN17QQuickTextPrivate15setupTextLayoutEPd(
    QQuickTextPrivate *self,
    qreal *const baseline) {
  return new QRectF(self->setupTextLayout(baseline));
}

//  void QQuickTextPrivate::setupCustomLineGeometry(QTextLine &line, qreal
//      &height, int fullLayoutTextLength, int lineOffset)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickTextPrivate23setupCustomLineGeometryER9QTextLineRdii(
    QQuickTextPrivate *self,
    QTextLine *line,
    qreal *height,
    int fullLayoutTextLength,
    int lineOffset) {
  self->setupCustomLineGeometry(
      *line,
      *height,
      fullLayoutTextLength,
      lineOffset);
}

//  bool QQuickTextPrivate::isLinkActivatedConnected()
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QQuickTextPrivate24isLinkActivatedConnectedEv(
    QQuickTextPrivate *self) {
  return self->isLinkActivatedConnected();
}

//  bool QQuickTextPrivate::isLinkHoveredConnected()
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QQuickTextPrivate22isLinkHoveredConnectedEv(
    QQuickTextPrivate *self) {
  return self->isLinkHoveredConnected();
}

//  QList<LinkDesc> QQuickTextPrivate::getLinks() const
extern "C" Q_DECL_EXPORT
QList<QQuickTextPrivate::LinkDesc> *ritual_ZNK17QQuickTextPrivate8getLinksEv(
    const QQuickTextPrivate *self) {
  return new QList<QQuickTextPrivate::LinkDesc>(self->getLinks());
}

//  QString QQuickTextPrivate::anchorAt(const QTextLayout *layout, const
//      QPointF &mousePos)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN17QQuickTextPrivate8anchorAtEPK11QTextLayoutRK7QPointF(
    const QTextLayout *layout,
    const QPointF *mousePos) {
  return new QString(QQuickTextPrivate::anchorAt(layout, *mousePos));
}

//  QString QQuickTextPrivate::anchorAt(const QPointF &pos) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK17QQuickTextPrivate8anchorAtERK7QPointF(
    const QQuickTextPrivate *self,
    const QPointF *pos) {
  return new QString(self->anchorAt(*pos));
}

//  qreal QQuickTextPrivate::lineHeight() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK17QQuickTextPrivate10lineHeightEv(
    const QQuickTextPrivate *self) {
  return self->lineHeight();
}

//  int QQuickTextPrivate::maximumLineCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QQuickTextPrivate16maximumLineCountEv(
    const QQuickTextPrivate *self) {
  return self->maximumLineCount();
}

//  int QQuickTextPrivate::renderTypeQuality() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QQuickTextPrivate17renderTypeQualityEv(
    const QQuickTextPrivate *self) {
  return self->renderTypeQuality();
}

//  QQuickText::LineHeightMode QQuickTextPrivate::lineHeightMode() const
extern "C" Q_DECL_EXPORT
QQuickText::LineHeightMode ritual_ZNK17QQuickTextPrivate14lineHeightModeEv(
    const QQuickTextPrivate *self) {
  return self->lineHeightMode();
}

//  QQuickText::FontSizeMode QQuickTextPrivate::fontSizeMode() const
extern "C" Q_DECL_EXPORT
QQuickText::FontSizeMode ritual_ZNK17QQuickTextPrivate12fontSizeModeEv(
    const QQuickTextPrivate *self) {
  return self->fontSizeMode();
}

//  int QQuickTextPrivate::minimumPixelSize() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QQuickTextPrivate16minimumPixelSizeEv(
    const QQuickTextPrivate *self) {
  return self->minimumPixelSize();
}

//  int QQuickTextPrivate::minimumPointSize() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK17QQuickTextPrivate16minimumPointSizeEv(
    const QQuickTextPrivate *self) {
  return self->minimumPointSize();
}

//  QQuickTextPrivate *QQuickTextPrivate::get(QQuickText *t)
extern "C" Q_DECL_EXPORT
QQuickTextPrivate *ritual_ZN17QQuickTextPrivate3getEP10QQuickText(
    QQuickText *t) {
  return QQuickTextPrivate::get(t);
}

//  a Python function taken by a CuteQQuickTextPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickTextPrivate(
    QQuickTextPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickTextPrivate *>(self)->take(key, call);
}

//  void QQuickTextPrivate::mirrorChange()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QQuickTextPrivate12mirrorChangeEv(
    QQuickTextPrivate *self) {
  self->QQuickTextPrivate::mirrorChange();
}

//  bool QQuickTextPrivate::transformChanged(QQuickItem *transformedItem)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN17QQuickTextPrivate16transformChangedEP10QQuickItem(
    QQuickTextPrivate *self,
    QQuickItem *transformedItem) {
  return self->QQuickTextPrivate::transformChanged(transformedItem);
}

//  qreal QQuickTextPrivate::getImplicitWidth() const
extern "C" Q_DECL_EXPORT
qreal ritual_own_ZNK17QQuickTextPrivate16getImplicitWidthEv(
    const QQuickTextPrivate *self) {
  return self->QQuickTextPrivate::getImplicitWidth();
}

//  qreal QQuickTextPrivate::getImplicitHeight() const
extern "C" Q_DECL_EXPORT
qreal ritual_own_ZNK17QQuickTextPrivate17getImplicitHeightEv(
    const QQuickTextPrivate *self) {
  return self->QQuickTextPrivate::getImplicitHeight();
}

//  a QList<QQuickTextPrivate::LinkDesc> a ritual of QQuickTextPrivate gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQuickTextPrivate__QList_QQuickTextPrivate_LinkDesc(
    QList<QQuickTextPrivate::LinkDesc> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qfont.h>
#include <QtGui/qfontinfo.h>

//  reads the data member QRectF QQuickTextPrivate::layedOutTextRect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_17QQuickTextPrivate16layedOutTextRect(
    QQuickTextPrivate *self) {
  return &self->layedOutTextRect;
}

//  writes the data member QRectF QQuickTextPrivate::layedOutTextRect
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate16layedOutTextRect(
    QQuickTextPrivate *self,
    const QRectF *value) {
  self->layedOutTextRect = *value;
}

//  reads the data member QSizeF QQuickTextPrivate::advance
extern "C" Q_DECL_EXPORT
QSizeF *ritual_get_17QQuickTextPrivate7advance(QQuickTextPrivate *self) {
  return &self->advance;
}

//  writes the data member QSizeF QQuickTextPrivate::advance
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate7advance(
    QQuickTextPrivate *self,
    const QSizeF *value) {
  self->advance = *value;
}

//  reads the data member QString QQuickTextPrivate::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QQuickTextPrivate4text(QQuickTextPrivate *self) {
  return new QString(self->text);
}

//  writes the data member QString QQuickTextPrivate::text
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate4text(
    QQuickTextPrivate *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member QFont QQuickTextPrivate::font
extern "C" Q_DECL_EXPORT
QFont *ritual_get_17QQuickTextPrivate4font(QQuickTextPrivate *self) {
  return &self->font;
}

//  writes the data member QFont QQuickTextPrivate::font
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate4font(
    QQuickTextPrivate *self,
    const QFont *value) {
  self->font = *value;
}

//  reads the data member QFont QQuickTextPrivate::sourceFont
extern "C" Q_DECL_EXPORT
QFont *ritual_get_17QQuickTextPrivate10sourceFont(QQuickTextPrivate *self) {
  return &self->sourceFont;
}

//  writes the data member QFont QQuickTextPrivate::sourceFont
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate10sourceFont(
    QQuickTextPrivate *self,
    const QFont *value) {
  self->sourceFont = *value;
}

//  reads the data member QFontInfo QQuickTextPrivate::fontInfo
extern "C" Q_DECL_EXPORT
QFontInfo *ritual_get_17QQuickTextPrivate8fontInfo(QQuickTextPrivate *self) {
  return &self->fontInfo;
}

//  writes the data member QFontInfo QQuickTextPrivate::fontInfo
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate8fontInfo(
    QQuickTextPrivate *self,
    const QFontInfo *value) {
  self->fontInfo = *value;
}

//  reads the data member qreal QQuickTextPrivate::lineWidth
extern "C" Q_DECL_EXPORT
qreal ritual_get_17QQuickTextPrivate9lineWidth(QQuickTextPrivate *self) {
  return self->lineWidth;
}

//  writes the data member qreal QQuickTextPrivate::lineWidth
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate9lineWidth(
    QQuickTextPrivate *self,
    qreal value) {
  self->lineWidth = value;
}

//  reads the data member QRgb QQuickTextPrivate::color
extern "C" Q_DECL_EXPORT
QRgb ritual_get_17QQuickTextPrivate5color(QQuickTextPrivate *self) {
  return self->color;
}

//  writes the data member QRgb QQuickTextPrivate::color
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate5color(
    QQuickTextPrivate *self,
    QRgb value) {
  self->color = value;
}

//  reads the data member QRgb QQuickTextPrivate::linkColor
extern "C" Q_DECL_EXPORT
QRgb ritual_get_17QQuickTextPrivate9linkColor(QQuickTextPrivate *self) {
  return self->linkColor;
}

//  writes the data member QRgb QQuickTextPrivate::linkColor
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate9linkColor(
    QQuickTextPrivate *self,
    QRgb value) {
  self->linkColor = value;
}

//  reads the data member QRgb QQuickTextPrivate::styleColor
extern "C" Q_DECL_EXPORT
QRgb ritual_get_17QQuickTextPrivate10styleColor(QQuickTextPrivate *self) {
  return self->styleColor;
}

//  writes the data member QRgb QQuickTextPrivate::styleColor
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate10styleColor(
    QQuickTextPrivate *self,
    QRgb value) {
  self->styleColor = value;
}

//  reads the data member int QQuickTextPrivate::lineCount
extern "C" Q_DECL_EXPORT
int ritual_get_17QQuickTextPrivate9lineCount(QQuickTextPrivate *self) {
  return self->lineCount;
}

//  writes the data member int QQuickTextPrivate::lineCount
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate9lineCount(
    QQuickTextPrivate *self,
    int value) {
  self->lineCount = value;
}

//  reads the data member int QQuickTextPrivate::multilengthEos
extern "C" Q_DECL_EXPORT
int ritual_get_17QQuickTextPrivate14multilengthEos(QQuickTextPrivate *self) {
  return self->multilengthEos;
}

//  writes the data member int QQuickTextPrivate::multilengthEos
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate14multilengthEos(
    QQuickTextPrivate *self,
    int value) {
  self->multilengthEos = value;
}

//  reads the data member QQuickText::TextElideMode
//      QQuickTextPrivate::elideMode
extern "C" Q_DECL_EXPORT
QQuickText::TextElideMode ritual_get_17QQuickTextPrivate9elideMode(
    QQuickTextPrivate *self) {
  return self->elideMode;
}

//  writes the data member QQuickText::TextElideMode
//      QQuickTextPrivate::elideMode
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate9elideMode(
    QQuickTextPrivate *self,
    QQuickText::TextElideMode value) {
  self->elideMode = value;
}

//  reads the data member QQuickText::HAlignment QQuickTextPrivate::hAlign
extern "C" Q_DECL_EXPORT
QQuickText::HAlignment ritual_get_17QQuickTextPrivate6hAlign(
    QQuickTextPrivate *self) {
  return self->hAlign;
}

//  writes the data member QQuickText::HAlignment QQuickTextPrivate::hAlign
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate6hAlign(
    QQuickTextPrivate *self,
    QQuickText::HAlignment value) {
  self->hAlign = value;
}

//  reads the data member QQuickText::VAlignment QQuickTextPrivate::vAlign
extern "C" Q_DECL_EXPORT
QQuickText::VAlignment ritual_get_17QQuickTextPrivate6vAlign(
    QQuickTextPrivate *self) {
  return self->vAlign;
}

//  writes the data member QQuickText::VAlignment QQuickTextPrivate::vAlign
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate6vAlign(
    QQuickTextPrivate *self,
    QQuickText::VAlignment value) {
  self->vAlign = value;
}

//  reads the data member QQuickText::TextFormat QQuickTextPrivate::format
extern "C" Q_DECL_EXPORT
QQuickText::TextFormat ritual_get_17QQuickTextPrivate6format(
    QQuickTextPrivate *self) {
  return self->format;
}

//  writes the data member QQuickText::TextFormat QQuickTextPrivate::format
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate6format(
    QQuickTextPrivate *self,
    QQuickText::TextFormat value) {
  self->format = value;
}

//  reads the data member QQuickText::WrapMode QQuickTextPrivate::wrapMode
extern "C" Q_DECL_EXPORT
QQuickText::WrapMode ritual_get_17QQuickTextPrivate8wrapMode(
    QQuickTextPrivate *self) {
  return self->wrapMode;
}

//  writes the data member QQuickText::WrapMode QQuickTextPrivate::wrapMode
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate8wrapMode(
    QQuickTextPrivate *self,
    QQuickText::WrapMode value) {
  self->wrapMode = value;
}

//  reads the data member QQuickText::TextStyle QQuickTextPrivate::style
extern "C" Q_DECL_EXPORT
QQuickText::TextStyle ritual_get_17QQuickTextPrivate5style(
    QQuickTextPrivate *self) {
  return self->style;
}

//  writes the data member QQuickText::TextStyle QQuickTextPrivate::style
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate5style(
    QQuickTextPrivate *self,
    QQuickText::TextStyle value) {
  self->style = value;
}

//  reads the data member QQuickText::RenderType
//      QQuickTextPrivate::renderType
extern "C" Q_DECL_EXPORT
QQuickText::RenderType ritual_get_17QQuickTextPrivate10renderType(
    QQuickTextPrivate *self) {
  return self->renderType;
}

//  writes the data member QQuickText::RenderType
//      QQuickTextPrivate::renderType
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate10renderType(
    QQuickTextPrivate *self,
    QQuickText::RenderType value) {
  self->renderType = value;
}

//  reads the data member UpdateType QQuickTextPrivate::updateType
extern "C" Q_DECL_EXPORT
QQuickTextPrivate::UpdateType ritual_get_17QQuickTextPrivate10updateType(
    QQuickTextPrivate *self) {
  return self->updateType;
}

//  writes the data member UpdateType QQuickTextPrivate::updateType
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate10updateType(
    QQuickTextPrivate *self,
    QQuickTextPrivate::UpdateType value) {
  self->updateType = value;
}

//  reads the data member QString QQuickTextPrivate::assignedFont
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QQuickTextPrivate12assignedFont(
    QQuickTextPrivate *self) {
  return new QString(self->assignedFont);
}

//  writes the data member QString QQuickTextPrivate::assignedFont
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate12assignedFont(
    QQuickTextPrivate *self,
    const QString *value) {
  self->assignedFont = *value;
}

//  reads the data member bool QQuickTextPrivate::maximumLineCountValid
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickTextPrivate21maximumLineCountValid(
    QQuickTextPrivate *self) {
  return self->maximumLineCountValid;
}

//  writes the data member bool QQuickTextPrivate::maximumLineCountValid
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate21maximumLineCountValid(
    QQuickTextPrivate *self,
    bool value) {
  self->maximumLineCountValid = value;
}

//  reads the data member bool QQuickTextPrivate::updateOnComponentComplete
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickTextPrivate25updateOnComponentComplete(
    QQuickTextPrivate *self) {
  return self->updateOnComponentComplete;
}

//  writes the data member bool QQuickTextPrivate::updateOnComponentComplete
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate25updateOnComponentComplete(
    QQuickTextPrivate *self,
    bool value) {
  self->updateOnComponentComplete = value;
}

//  reads the data member bool QQuickTextPrivate::richText
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickTextPrivate8richText(QQuickTextPrivate *self) {
  return self->richText;
}

//  writes the data member bool QQuickTextPrivate::richText
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate8richText(
    QQuickTextPrivate *self,
    bool value) {
  self->richText = value;
}

//  reads the data member bool QQuickTextPrivate::styledText
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickTextPrivate10styledText(QQuickTextPrivate *self) {
  return self->styledText;
}

//  writes the data member bool QQuickTextPrivate::styledText
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate10styledText(
    QQuickTextPrivate *self,
    bool value) {
  self->styledText = value;
}

//  reads the data member bool QQuickTextPrivate::markdownText
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickTextPrivate12markdownText(QQuickTextPrivate *self) {
  return self->markdownText;
}

//  writes the data member bool QQuickTextPrivate::markdownText
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate12markdownText(
    QQuickTextPrivate *self,
    bool value) {
  self->markdownText = value;
}

//  reads the data member bool QQuickTextPrivate::widthExceeded
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickTextPrivate13widthExceeded(QQuickTextPrivate *self) {
  return self->widthExceeded;
}

//  writes the data member bool QQuickTextPrivate::widthExceeded
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate13widthExceeded(
    QQuickTextPrivate *self,
    bool value) {
  self->widthExceeded = value;
}

//  reads the data member bool QQuickTextPrivate::heightExceeded
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickTextPrivate14heightExceeded(
    QQuickTextPrivate *self) {
  return self->heightExceeded;
}

//  writes the data member bool QQuickTextPrivate::heightExceeded
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate14heightExceeded(
    QQuickTextPrivate *self,
    bool value) {
  self->heightExceeded = value;
}

//  reads the data member bool QQuickTextPrivate::internalWidthUpdate
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickTextPrivate19internalWidthUpdate(
    QQuickTextPrivate *self) {
  return self->internalWidthUpdate;
}

//  writes the data member bool QQuickTextPrivate::internalWidthUpdate
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate19internalWidthUpdate(
    QQuickTextPrivate *self,
    bool value) {
  self->internalWidthUpdate = value;
}

//  reads the data member bool QQuickTextPrivate::requireImplicitSize
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickTextPrivate19requireImplicitSize(
    QQuickTextPrivate *self) {
  return self->requireImplicitSize;
}

//  writes the data member bool QQuickTextPrivate::requireImplicitSize
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate19requireImplicitSize(
    QQuickTextPrivate *self,
    bool value) {
  self->requireImplicitSize = value;
}

//  reads the data member bool QQuickTextPrivate::implicitWidthValid
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickTextPrivate18implicitWidthValid(
    QQuickTextPrivate *self) {
  return self->implicitWidthValid;
}

//  writes the data member bool QQuickTextPrivate::implicitWidthValid
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate18implicitWidthValid(
    QQuickTextPrivate *self,
    bool value) {
  self->implicitWidthValid = value;
}

//  reads the data member bool QQuickTextPrivate::implicitHeightValid
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickTextPrivate19implicitHeightValid(
    QQuickTextPrivate *self) {
  return self->implicitHeightValid;
}

//  writes the data member bool QQuickTextPrivate::implicitHeightValid
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate19implicitHeightValid(
    QQuickTextPrivate *self,
    bool value) {
  self->implicitHeightValid = value;
}

//  reads the data member bool QQuickTextPrivate::truncated
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickTextPrivate9truncated(QQuickTextPrivate *self) {
  return self->truncated;
}

//  writes the data member bool QQuickTextPrivate::truncated
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate9truncated(
    QQuickTextPrivate *self,
    bool value) {
  self->truncated = value;
}

//  reads the data member bool QQuickTextPrivate::hAlignImplicit
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickTextPrivate14hAlignImplicit(
    QQuickTextPrivate *self) {
  return self->hAlignImplicit;
}

//  writes the data member bool QQuickTextPrivate::hAlignImplicit
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate14hAlignImplicit(
    QQuickTextPrivate *self,
    bool value) {
  self->hAlignImplicit = value;
}

//  reads the data member bool QQuickTextPrivate::rightToLeftText
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickTextPrivate15rightToLeftText(
    QQuickTextPrivate *self) {
  return self->rightToLeftText;
}

//  writes the data member bool QQuickTextPrivate::rightToLeftText
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate15rightToLeftText(
    QQuickTextPrivate *self,
    bool value) {
  self->rightToLeftText = value;
}

//  reads the data member bool QQuickTextPrivate::layoutTextElided
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickTextPrivate16layoutTextElided(
    QQuickTextPrivate *self) {
  return self->layoutTextElided;
}

//  writes the data member bool QQuickTextPrivate::layoutTextElided
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate16layoutTextElided(
    QQuickTextPrivate *self,
    bool value) {
  self->layoutTextElided = value;
}

//  reads the data member bool QQuickTextPrivate::textHasChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickTextPrivate14textHasChanged(
    QQuickTextPrivate *self) {
  return self->textHasChanged;
}

//  writes the data member bool QQuickTextPrivate::textHasChanged
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate14textHasChanged(
    QQuickTextPrivate *self,
    bool value) {
  self->textHasChanged = value;
}

//  reads the data member bool QQuickTextPrivate::needToUpdateLayout
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickTextPrivate18needToUpdateLayout(
    QQuickTextPrivate *self) {
  return self->needToUpdateLayout;
}

//  writes the data member bool QQuickTextPrivate::needToUpdateLayout
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate18needToUpdateLayout(
    QQuickTextPrivate *self,
    bool value) {
  self->needToUpdateLayout = value;
}

//  reads the data member bool QQuickTextPrivate::formatModifiesFontSize
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickTextPrivate22formatModifiesFontSize(
    QQuickTextPrivate *self) {
  return self->formatModifiesFontSize;
}

//  writes the data member bool QQuickTextPrivate::formatModifiesFontSize
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate22formatModifiesFontSize(
    QQuickTextPrivate *self,
    bool value) {
  self->formatModifiesFontSize = value;
}

//  reads the data member bool QQuickTextPrivate::polishSize
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickTextPrivate10polishSize(QQuickTextPrivate *self) {
  return self->polishSize;
}

//  writes the data member bool QQuickTextPrivate::polishSize
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate10polishSize(
    QQuickTextPrivate *self,
    bool value) {
  self->polishSize = value;
}

//  reads the data member bool QQuickTextPrivate::updateSizeRecursionGuard
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickTextPrivate24updateSizeRecursionGuard(
    QQuickTextPrivate *self) {
  return self->updateSizeRecursionGuard;
}

//  writes the data member bool QQuickTextPrivate::updateSizeRecursionGuard
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate24updateSizeRecursionGuard(
    QQuickTextPrivate *self,
    bool value) {
  self->updateSizeRecursionGuard = value;
}

//  reads the data member bool QQuickTextPrivate::containsUnscalableGlyphs
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickTextPrivate24containsUnscalableGlyphs(
    QQuickTextPrivate *self) {
  return self->containsUnscalableGlyphs;
}

//  writes the data member bool QQuickTextPrivate::containsUnscalableGlyphs
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickTextPrivate24containsUnscalableGlyphs(
    QQuickTextPrivate *self,
    bool value) {
  self->containsUnscalableGlyphs = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickTextPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickTextPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickTextPrivate>());
}
