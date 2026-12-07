//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquicktextedit_p_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquicktextedit_p.h>
#include <QtQuick/private/qquicktextedit_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <cstring>

//  A QQuickTextEditPrivate that Python can take functions over in. Every QQuickTextEditPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickTextEditPrivateCall0)(const void *, int *);
typedef bool (*CuteQQuickTextEditPrivateCall1)(const void *, QQuickItem *, int *);
typedef qreal (*CuteQQuickTextEditPrivateCall2)(const void *, int *);
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef bool (*CuteQQuickTextEditPrivateCall3)(const void *, QContextMenuEvent *, int *);
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#if QT_CONFIG(accessibility)
typedef void (*CuteQQuickTextEditPrivateCall4)(const void *, bool, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQQuickTextEditPrivateCall5)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
typedef void (*CuteQQuickTextEditPrivateCall6)(const void *, QQuickPointerHandler *, int *);
typedef void (*CuteQQuickTextEditPrivateCall7)(const void *, QQuickPointerHandler *, int *);
typedef void * (*CuteQQuickTextEditPrivateCall8)(const void *, const QMetaObject *, int *);
typedef void (*CuteQQuickTextEditPrivateCall9)(const void *, QQuickItem *, bool, int *);
typedef bool (*CuteQQuickTextEditPrivateCall10)(const void *, int, int *);
typedef qreal (*CuteQQuickTextEditPrivateCall11)(const void *, int *);
typedef void (*CuteQQuickTextEditPrivateCall12)(const void *, int *);
typedef void (*CuteQQuickTextEditPrivateCall13)(const void *, int *);
typedef bool (*CuteQQuickTextEditPrivateCall14)(const void *, QPointerEvent *, bool, int *);
typedef void (*CuteQQuickTextEditPrivateCall15)(const void *, bool, int *);
typedef void * (*CuteQQuickTextEditPrivateCall16)(const void *, int *);
typedef void (*CuteQQuickTextEditPrivateCall17)(const void *, int *);
typedef void (*CuteQQuickTextEditPrivateCall18)(const void *, int, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickTextEditPrivateCall19)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickTextEditPrivate : public QQuickTextEditPrivate {
public:
  using QQuickTextEditPrivate::QQuickTextEditPrivate;
  void *taken[20] = {};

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
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate22handleContextMenuEventEP17QContextMenuEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN11QAccessible18ActivationObserver26accessibilityActiveChangedEb")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate14accessibleRoleEv")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate17addPointerHandlerEP20QQuickPointerHandler")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate20removePointerHandlerEP20QQuickPointerHandler")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate33attachedPropertyPropagator_parentEPK11QMetaObject")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate25registerAsContainmentMaskEP10QQuickItemb")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate24setLastFocusChangeReasonEN2Qt11FocusReasonE")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate17getImplicitHeightEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate20implicitWidthChangedEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate21implicitHeightChangedEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate18handlePointerEventEP13QPointerEventb")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate10setVisibleEb")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate19createTransformNodeEv")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate12updatePolishEv")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate12dumpItemTreeEi")) {
      taken[18] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[19] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void QQuickTextEditPrivate::mirrorChange()
  void mirrorChange() override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickTextEditPrivateCall0 call = reinterpret_cast<CuteQQuickTextEditPrivateCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickTextEditPrivate::mirrorChange();
  }

  //  bool QQuickTextEditPrivate::transformChanged(QQuickItem
  //      *transformedItem)
  bool transformChanged(QQuickItem *transformedItem) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickTextEditPrivateCall1 call = reinterpret_cast<CuteQQuickTextEditPrivateCall1>(taken[1]);
      bool given = call(this, transformedItem, &handled);
      if (handled) return given;
    }
    return QQuickTextEditPrivate::transformChanged(transformedItem);
  }

  //  qreal QQuickTextEditPrivate::getImplicitWidth() const
  qreal getImplicitWidth() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickTextEditPrivateCall2 call = reinterpret_cast<CuteQQuickTextEditPrivateCall2>(taken[2]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return QQuickTextEditPrivate::getImplicitWidth();
  }

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
  //  bool QQuickTextEditPrivate::handleContextMenuEvent(QContextMenuEvent
  //      *event)
  bool handleContextMenuEvent(QContextMenuEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuickTextEditPrivateCall3 call = reinterpret_cast<CuteQQuickTextEditPrivateCall3>(taken[3]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QQuickTextEditPrivate::handleContextMenuEvent(event);
  }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

#if QT_CONFIG(accessibility)
  //  void QQuickTextEditPrivate::accessibilityActiveChanged(bool active)
  void accessibilityActiveChanged(bool active) override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuickTextEditPrivateCall4 call = reinterpret_cast<CuteQQuickTextEditPrivateCall4>(taken[4]);
      call(this, active, &handled);
      if (handled) return;
    }
    QQuickTextEditPrivate::accessibilityActiveChanged(active);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessible::Role QQuickTextEditPrivate::accessibleRole() const
  QAccessible::Role accessibleRole() const override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuickTextEditPrivateCall5 call = reinterpret_cast<CuteQQuickTextEditPrivateCall5>(taken[5]);
      int given = call(this, &handled);
      if (handled) return static_cast<QAccessible::Role>(given);
    }
    return QQuickTextEditPrivate::accessibleRole();
  }
#endif  // QT_CONFIG(accessibility)

  //  void QQuickItemPrivate::addPointerHandler(QQuickPointerHandler *h)
  void addPointerHandler(QQuickPointerHandler *h) override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuickTextEditPrivateCall6 call = reinterpret_cast<CuteQQuickTextEditPrivateCall6>(taken[6]);
      call(this, h, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::addPointerHandler(h);
  }

  //  void QQuickItemPrivate::removePointerHandler(QQuickPointerHandler *h)
  void removePointerHandler(QQuickPointerHandler *h) override {
    if (taken[7]) {
      int handled = 0;
      CuteQQuickTextEditPrivateCall7 call = reinterpret_cast<CuteQQuickTextEditPrivateCall7>(taken[7]);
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
    if (taken[8]) {
      int handled = 0;
      CuteQQuickTextEditPrivateCall8 call = reinterpret_cast<CuteQQuickTextEditPrivateCall8>(taken[8]);
      void * given = call(this, attachedType, &handled);
      if (handled) return static_cast<QtPrivate::QQuickAttachedPropertyPropagator *>(given);
    }
    return QQuickItemPrivate::attachedPropertyPropagator_parent(attachedType);
  }

  //  void QQuickItemPrivate::registerAsContainmentMask(QQuickItem *a0,
  //      bool a1)
  void registerAsContainmentMask(QQuickItem *a0, bool a1) override {
    if (taken[9]) {
      int handled = 0;
      CuteQQuickTextEditPrivateCall9 call = reinterpret_cast<CuteQQuickTextEditPrivateCall9>(taken[9]);
      call(this, a0, a1, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::registerAsContainmentMask(a0, a1);
  }

  //  bool QQuickItemPrivate::setLastFocusChangeReason(Qt::FocusReason
  //      reason)
  bool setLastFocusChangeReason(Qt::FocusReason reason) override {
    if (taken[10]) {
      int handled = 0;
      CuteQQuickTextEditPrivateCall10 call = reinterpret_cast<CuteQQuickTextEditPrivateCall10>(taken[10]);
      bool given = call(this, static_cast<int>(reason), &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::setLastFocusChangeReason(reason);
  }

  //  qreal QQuickItemPrivate::getImplicitHeight() const
  qreal getImplicitHeight() const override {
    if (taken[11]) {
      int handled = 0;
      CuteQQuickTextEditPrivateCall11 call = reinterpret_cast<CuteQQuickTextEditPrivateCall11>(taken[11]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::getImplicitHeight();
  }

  //  void QQuickItemPrivate::implicitWidthChanged()
  void implicitWidthChanged() override {
    if (taken[12]) {
      int handled = 0;
      CuteQQuickTextEditPrivateCall12 call = reinterpret_cast<CuteQQuickTextEditPrivateCall12>(taken[12]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::implicitWidthChanged();
  }

  //  void QQuickItemPrivate::implicitHeightChanged()
  void implicitHeightChanged() override {
    if (taken[13]) {
      int handled = 0;
      CuteQQuickTextEditPrivateCall13 call = reinterpret_cast<CuteQQuickTextEditPrivateCall13>(taken[13]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::implicitHeightChanged();
  }

  //  bool QQuickItemPrivate::handlePointerEvent(QPointerEvent *a0, bool
  //      avoidGrabbers)
  bool handlePointerEvent(QPointerEvent *a0, bool avoidGrabbers) override {
    if (taken[14]) {
      int handled = 0;
      CuteQQuickTextEditPrivateCall14 call = reinterpret_cast<CuteQQuickTextEditPrivateCall14>(taken[14]);
      bool given = call(this, a0, avoidGrabbers, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::handlePointerEvent(a0, avoidGrabbers);
  }

  //  void QQuickItemPrivate::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[15]) {
      int handled = 0;
      CuteQQuickTextEditPrivateCall15 call = reinterpret_cast<CuteQQuickTextEditPrivateCall15>(taken[15]);
      call(this, visible, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::setVisible(visible);
  }

  //  QSGTransformNode *QQuickItemPrivate::createTransformNode()
  QSGTransformNode *createTransformNode() override {
    if (taken[16]) {
      int handled = 0;
      CuteQQuickTextEditPrivateCall16 call = reinterpret_cast<CuteQQuickTextEditPrivateCall16>(taken[16]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QSGTransformNode *>(given);
    }
    return QQuickItemPrivate::createTransformNode();
  }

  //  void QQuickItemPrivate::updatePolish()
  void updatePolish() override {
    if (taken[17]) {
      int handled = 0;
      CuteQQuickTextEditPrivateCall17 call = reinterpret_cast<CuteQQuickTextEditPrivateCall17>(taken[17]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::updatePolish();
  }

  //  void QQuickItemPrivate::dumpItemTree(int indent) const
  void dumpItemTree(int indent) const override {
    if (taken[18]) {
      int handled = 0;
      CuteQQuickTextEditPrivateCall18 call = reinterpret_cast<CuteQQuickTextEditPrivateCall18>(taken[18]);
      call(this, indent, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::dumpItemTree(indent);
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[19]) {
      int handled = 0;
      CuteQQuickTextEditPrivateCall19 call = reinterpret_cast<CuteQQuickTextEditPrivateCall19>(taken[19]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickTextEdit *QQuickTextEditPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickTextEdit *ritual_ZN21QQuickTextEditPrivate6q_funcEv(
    QQuickTextEditPrivate *self) {
  return self->q_func();
}

//  const QQuickTextEdit *QQuickTextEditPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickTextEdit *ritual_ZNK21QQuickTextEditPrivate6q_funcEv(
    const QQuickTextEditPrivate *self) {
  return self->q_func();
}

//  QQuickTextEditPrivate::QQuickTextEditPrivate()
extern "C" Q_DECL_EXPORT
QQuickTextEditPrivate *ritual_ZN21QQuickTextEditPrivateC1Ev() {
  return new CuteQQuickTextEditPrivate();
}

//  QQuickTextEditPrivate::~QQuickTextEditPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTextEditPrivateD1Ev(QQuickTextEditPrivate *self) {
  delete self;
}

//  QQuickTextEditPrivate *QQuickTextEditPrivate::get(QQuickTextEdit *item)
extern "C" Q_DECL_EXPORT
QQuickTextEditPrivate *ritual_ZN21QQuickTextEditPrivate3getEP14QQuickTextEdit(
    QQuickTextEdit *item) {
  return QQuickTextEditPrivate::get(item);
}

//  void QQuickTextEditPrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTextEditPrivate4initEv(QQuickTextEditPrivate *self) {
  self->init();
}

//  void QQuickTextEditPrivate::resetInputMethod()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTextEditPrivate16resetInputMethodEv(
    QQuickTextEditPrivate *self) {
  self->resetInputMethod();
}

//  void QQuickTextEditPrivate::updateDefaultTextOption()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTextEditPrivate23updateDefaultTextOptionEv(
    QQuickTextEditPrivate *self) {
  self->updateDefaultTextOption();
}

//  void QQuickTextEditPrivate::onDocumentStatusChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTextEditPrivate23onDocumentStatusChangedEv(
    QQuickTextEditPrivate *self) {
  self->onDocumentStatusChanged();
}

//  bool QQuickTextEditPrivate::determineHorizontalAlignment()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QQuickTextEditPrivate28determineHorizontalAlignmentEv(
    QQuickTextEditPrivate *self) {
  return self->determineHorizontalAlignment();
}

//  bool QQuickTextEditPrivate::setHAlign(QQuickTextEdit::HAlignment a0, bool
//      forceAlign)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QQuickTextEditPrivate9setHAlignEN14QQuickTextEdit10HAlignmentEb(
    QQuickTextEditPrivate *self,
    QQuickTextEdit::HAlignment a0,
    bool forceAlign) {
  return self->setHAlign(a0, forceAlign);
}

//  void QQuickTextEditPrivate::mirrorChange()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTextEditPrivate12mirrorChangeEv(
    QQuickTextEditPrivate *self) {
  self->mirrorChange();
}

//  bool QQuickTextEditPrivate::transformChanged(QQuickItem *transformedItem)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QQuickTextEditPrivate16transformChangedEP10QQuickItem(
    QQuickTextEditPrivate *self,
    QQuickItem *transformedItem) {
  return self->transformChanged(transformedItem);
}

//  qreal QQuickTextEditPrivate::getImplicitWidth() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK21QQuickTextEditPrivate16getImplicitWidthEv(
    const QQuickTextEditPrivate *self) {
  return self->getImplicitWidth();
}

//  Qt::LayoutDirection QQuickTextEditPrivate::textDirection(const QString
//      &text) const
extern "C" Q_DECL_EXPORT
Qt::LayoutDirection ritual_ZNK21QQuickTextEditPrivate13textDirectionERK7QString(
    const QQuickTextEditPrivate *self,
    const QString *text) {
  return self->textDirection(*text);
}

//  bool QQuickTextEditPrivate::isLinkHoveredConnected()
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QQuickTextEditPrivate22isLinkHoveredConnectedEv(
    QQuickTextEditPrivate *self) {
  return self->isLinkHoveredConnected();
}

#if QT_CONFIG(cursor)
//  void QQuickTextEditPrivate::updateMouseCursorShape()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTextEditPrivate22updateMouseCursorShapeEv(
    QQuickTextEditPrivate *self) {
  self->updateMouseCursorShape();
}
#endif  // QT_CONFIG(cursor)

//  void QQuickTextEditPrivate::setNativeCursorEnabled(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTextEditPrivate22setNativeCursorEnabledEb(
    QQuickTextEditPrivate *self,
    bool a0) {
  self->setNativeCursorEnabled(a0);
}

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  bool QQuickTextEditPrivate::handleContextMenuEvent(QContextMenuEvent
//      *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QQuickTextEditPrivate22handleContextMenuEventEP17QContextMenuEvent(
    QQuickTextEditPrivate *self,
    QContextMenuEvent *event) {
  return self->handleContextMenuEvent(event);
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

//  void QQuickTextEditPrivate::handleFocusEvent(QFocusEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTextEditPrivate16handleFocusEventEP11QFocusEvent(
    QQuickTextEditPrivate *self,
    QFocusEvent *event) {
  self->handleFocusEvent(event);
}

//  void QQuickTextEditPrivate::addCurrentTextNodeToRoot(QQuickTextNodeEngine
//      *a0, QSGTransformNode *a1, QSGInternalTextNode *a2, TextNodeIterator
//      &a3, int startPos)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTextEditPrivate24addCurrentTextNodeToRootEP20QQuickTextNodeEngineP16QSGTransformNodeP19QSGInternalTextNodeRN5QListINS_4NodeEE8iteratorEi(
    QQuickTextEditPrivate *self,
    QQuickTextNodeEngine *a0,
    QSGTransformNode *a1,
    QSGInternalTextNode *a2,
    QQuickTextEditPrivate::TextNodeIterator *a3,
    int startPos) {
  self->addCurrentTextNodeToRoot(a0, a1, a2, *a3, startPos);
}

//  QSGInternalTextNode *QQuickTextEditPrivate::createTextNode()
extern "C" Q_DECL_EXPORT
QSGInternalTextNode *ritual_ZN21QQuickTextEditPrivate14createTextNodeEv(
    QQuickTextEditPrivate *self) {
  return self->createTextNode();
}

#if QT_CONFIG(im)
//  Qt::InputMethodHints QQuickTextEditPrivate::effectiveInputMethodHints()
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK21QQuickTextEditPrivate25effectiveInputMethodHintsEv(
    const QQuickTextEditPrivate *self) {
  return static_cast<int>(self->effectiveInputMethodHints().toInt());
}
#endif  // QT_CONFIG(im)

#if QT_CONFIG(accessibility)
//  void QQuickTextEditPrivate::accessibilityActiveChanged(bool active)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTextEditPrivate26accessibilityActiveChangedEb(
    QQuickTextEditPrivate *self,
    bool active) {
  self->accessibilityActiveChanged(active);
}
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
//  QAccessible::Role QQuickTextEditPrivate::accessibleRole() const
extern "C" Q_DECL_EXPORT
QAccessible::Role ritual_ZNK21QQuickTextEditPrivate14accessibleRoleEv(
    const QQuickTextEditPrivate *self) {
  return self->accessibleRole();
}
#endif  // QT_CONFIG(accessibility)

//  qreal QQuickTextEditPrivate::padding() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK21QQuickTextEditPrivate7paddingEv(
    const QQuickTextEditPrivate *self) {
  return self->padding();
}

//  void QQuickTextEditPrivate::setTopPadding(qreal value, bool reset)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTextEditPrivate13setTopPaddingEdb(
    QQuickTextEditPrivate *self,
    qreal value,
    bool reset) {
  self->setTopPadding(value, reset);
}

//  void QQuickTextEditPrivate::setLeftPadding(qreal value, bool reset)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTextEditPrivate14setLeftPaddingEdb(
    QQuickTextEditPrivate *self,
    qreal value,
    bool reset) {
  self->setLeftPadding(value, reset);
}

//  void QQuickTextEditPrivate::setRightPadding(qreal value, bool reset)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTextEditPrivate15setRightPaddingEdb(
    QQuickTextEditPrivate *self,
    qreal value,
    bool reset) {
  self->setRightPadding(value, reset);
}

//  void QQuickTextEditPrivate::setBottomPadding(qreal value, bool reset)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTextEditPrivate16setBottomPaddingEdb(
    QQuickTextEditPrivate *self,
    qreal value,
    bool reset) {
  self->setBottomPadding(value, reset);
}

//  bool QQuickTextEditPrivate::isImplicitResizeEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QQuickTextEditPrivate23isImplicitResizeEnabledEv(
    const QQuickTextEditPrivate *self) {
  return self->isImplicitResizeEnabled();
}

//  void QQuickTextEditPrivate::setImplicitResizeEnabled(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickTextEditPrivate24setImplicitResizeEnabledEb(
    QQuickTextEditPrivate *self,
    bool enabled) {
  self->setImplicitResizeEnabled(enabled);
}

//  QQuickTextEditPrivate as the QAccessible::ActivationObserver it is built
//      on
extern "C" Q_DECL_EXPORT
QAccessible::ActivationObserver *ritual_cast_QQuickTextEditPrivate_QAccessible_ActivationObserver(
    QQuickTextEditPrivate *self) {
  return static_cast<QAccessible::ActivationObserver *>(self);
}

//  a Python function taken by a CuteQQuickTextEditPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickTextEditPrivate(
    QQuickTextEditPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickTextEditPrivate *>(self)->take(key, call);
}

//  void QQuickTextEditPrivate::mirrorChange()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QQuickTextEditPrivate12mirrorChangeEv(
    QQuickTextEditPrivate *self) {
  self->QQuickTextEditPrivate::mirrorChange();
}

//  bool QQuickTextEditPrivate::transformChanged(QQuickItem *transformedItem)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN21QQuickTextEditPrivate16transformChangedEP10QQuickItem(
    QQuickTextEditPrivate *self,
    QQuickItem *transformedItem) {
  return self->QQuickTextEditPrivate::transformChanged(transformedItem);
}

//  qreal QQuickTextEditPrivate::getImplicitWidth() const
extern "C" Q_DECL_EXPORT
qreal ritual_own_ZNK21QQuickTextEditPrivate16getImplicitWidthEv(
    const QQuickTextEditPrivate *self) {
  return self->QQuickTextEditPrivate::getImplicitWidth();
}

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  bool QQuickTextEditPrivate::handleContextMenuEvent(QContextMenuEvent
//      *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN21QQuickTextEditPrivate22handleContextMenuEventEP17QContextMenuEvent(
    QQuickTextEditPrivate *self,
    QContextMenuEvent *event) {
  return self->QQuickTextEditPrivate::handleContextMenuEvent(event);
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

#if QT_CONFIG(accessibility)
//  void QQuickTextEditPrivate::accessibilityActiveChanged(bool active)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QQuickTextEditPrivate26accessibilityActiveChangedEb(
    QQuickTextEditPrivate *self,
    bool active) {
  self->QQuickTextEditPrivate::accessibilityActiveChanged(active);
}
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
//  QAccessible::Role QQuickTextEditPrivate::accessibleRole() const
extern "C" Q_DECL_EXPORT
QAccessible::Role ritual_own_ZNK21QQuickTextEditPrivate14accessibleRoleEv(
    const QQuickTextEditPrivate *self) {
  return self->QQuickTextEditPrivate::accessibleRole();
}
#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qcolor.h>
#include <QtCore/qsize.h>
#include <QtCore/qurl.h>
#include <QtGui/qfont.h>
#include <QtQuick/private/qquickpixmap_p.h>
#include <QtCore/qrect.h>
#include <QtCore/qlist.h>

//  reads the data member QColor QQuickTextEditPrivate::color
extern "C" Q_DECL_EXPORT
QColor *ritual_get_21QQuickTextEditPrivate5color(
    QQuickTextEditPrivate *self) {
  return &self->color;
}

//  writes the data member QColor QQuickTextEditPrivate::color
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate5color(
    QQuickTextEditPrivate *self,
    const QColor *value) {
  self->color = *value;
}

//  reads the data member QColor QQuickTextEditPrivate::selectionColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_21QQuickTextEditPrivate14selectionColor(
    QQuickTextEditPrivate *self) {
  return &self->selectionColor;
}

//  writes the data member QColor QQuickTextEditPrivate::selectionColor
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate14selectionColor(
    QQuickTextEditPrivate *self,
    const QColor *value) {
  self->selectionColor = *value;
}

//  reads the data member QColor QQuickTextEditPrivate::selectedTextColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_21QQuickTextEditPrivate17selectedTextColor(
    QQuickTextEditPrivate *self) {
  return &self->selectedTextColor;
}

//  writes the data member QColor QQuickTextEditPrivate::selectedTextColor
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate17selectedTextColor(
    QQuickTextEditPrivate *self,
    const QColor *value) {
  self->selectedTextColor = *value;
}

//  reads the data member QSizeF QQuickTextEditPrivate::contentSize
extern "C" Q_DECL_EXPORT
QSizeF *ritual_get_21QQuickTextEditPrivate11contentSize(
    QQuickTextEditPrivate *self) {
  return &self->contentSize;
}

//  writes the data member QSizeF QQuickTextEditPrivate::contentSize
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate11contentSize(
    QQuickTextEditPrivate *self,
    const QSizeF *value) {
  self->contentSize = *value;
}

//  reads the data member qreal QQuickTextEditPrivate::textMargin
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QQuickTextEditPrivate10textMargin(
    QQuickTextEditPrivate *self) {
  return self->textMargin;
}

//  writes the data member qreal QQuickTextEditPrivate::textMargin
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate10textMargin(
    QQuickTextEditPrivate *self,
    qreal value) {
  self->textMargin = value;
}

//  reads the data member qreal QQuickTextEditPrivate::xoff
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QQuickTextEditPrivate4xoff(QQuickTextEditPrivate *self) {
  return self->xoff;
}

//  writes the data member qreal QQuickTextEditPrivate::xoff
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate4xoff(
    QQuickTextEditPrivate *self,
    qreal value) {
  self->xoff = value;
}

//  reads the data member qreal QQuickTextEditPrivate::yoff
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QQuickTextEditPrivate4yoff(QQuickTextEditPrivate *self) {
  return self->yoff;
}

//  writes the data member qreal QQuickTextEditPrivate::yoff
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate4yoff(
    QQuickTextEditPrivate *self,
    qreal value) {
  self->yoff = value;
}

//  reads the data member QString QQuickTextEditPrivate::text
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QQuickTextEditPrivate4text(
    QQuickTextEditPrivate *self) {
  return new QString(self->text);
}

//  writes the data member QString QQuickTextEditPrivate::text
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate4text(
    QQuickTextEditPrivate *self,
    const QString *value) {
  self->text = *value;
}

//  reads the data member QUrl QQuickTextEditPrivate::baseUrl
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_21QQuickTextEditPrivate7baseUrl(
    QQuickTextEditPrivate *self) {
  return &self->baseUrl;
}

//  writes the data member QUrl QQuickTextEditPrivate::baseUrl
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate7baseUrl(
    QQuickTextEditPrivate *self,
    const QUrl *value) {
  self->baseUrl = *value;
}

//  reads the data member QFont QQuickTextEditPrivate::sourceFont
extern "C" Q_DECL_EXPORT
QFont *ritual_get_21QQuickTextEditPrivate10sourceFont(
    QQuickTextEditPrivate *self) {
  return &self->sourceFont;
}

//  writes the data member QFont QQuickTextEditPrivate::sourceFont
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate10sourceFont(
    QQuickTextEditPrivate *self,
    const QFont *value) {
  self->sourceFont = *value;
}

//  reads the data member QFont QQuickTextEditPrivate::font
extern "C" Q_DECL_EXPORT
QFont *ritual_get_21QQuickTextEditPrivate4font(QQuickTextEditPrivate *self) {
  return &self->font;
}

//  writes the data member QFont QQuickTextEditPrivate::font
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate4font(
    QQuickTextEditPrivate *self,
    const QFont *value) {
  self->font = *value;
}

//  reads the data member QQmlComponent *
//      QQuickTextEditPrivate::cursorComponent
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_get_21QQuickTextEditPrivate15cursorComponent(
    QQuickTextEditPrivate *self) {
  return self->cursorComponent;
}

//  writes the data member QQmlComponent *
//      QQuickTextEditPrivate::cursorComponent
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate15cursorComponent(
    QQuickTextEditPrivate *self,
    QQmlComponent *value) {
  self->cursorComponent = value;
}

//  reads the data member QQuickItem * QQuickTextEditPrivate::cursorItem
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_21QQuickTextEditPrivate10cursorItem(
    QQuickTextEditPrivate *self) {
  return self->cursorItem;
}

//  writes the data member QQuickItem * QQuickTextEditPrivate::cursorItem
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate10cursorItem(
    QQuickTextEditPrivate *self,
    QQuickItem *value) {
  self->cursorItem = value;
}

//  reads the data member QTextDocument * QQuickTextEditPrivate::document
extern "C" Q_DECL_EXPORT
QTextDocument *ritual_get_21QQuickTextEditPrivate8document(
    QQuickTextEditPrivate *self) {
  return self->document;
}

//  writes the data member QTextDocument * QQuickTextEditPrivate::document
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate8document(
    QQuickTextEditPrivate *self,
    QTextDocument *value) {
  self->document = value;
}

//  reads the data member QQuickTextControl * QQuickTextEditPrivate::control
extern "C" Q_DECL_EXPORT
QQuickTextControl *ritual_get_21QQuickTextEditPrivate7control(
    QQuickTextEditPrivate *self) {
  return self->control;
}

//  writes the data member QQuickTextControl * QQuickTextEditPrivate::control
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate7control(
    QQuickTextEditPrivate *self,
    QQuickTextControl *value) {
  self->control = value;
}

//  reads the data member QQuickTextDocument *
//      QQuickTextEditPrivate::quickDocument
extern "C" Q_DECL_EXPORT
QQuickTextDocument *ritual_get_21QQuickTextEditPrivate13quickDocument(
    QQuickTextEditPrivate *self) {
  return self->quickDocument;
}

//  writes the data member QQuickTextDocument *
//      QQuickTextEditPrivate::quickDocument
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate13quickDocument(
    QQuickTextEditPrivate *self,
    QQuickTextDocument *value) {
  self->quickDocument = value;
}

//  reads the data member QQuickTextSelection *
//      QQuickTextEditPrivate::cursorSelection
extern "C" Q_DECL_EXPORT
QQuickTextSelection *ritual_get_21QQuickTextEditPrivate15cursorSelection(
    QQuickTextEditPrivate *self) {
  return self->cursorSelection;
}

//  writes the data member QQuickTextSelection *
//      QQuickTextEditPrivate::cursorSelection
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate15cursorSelection(
    QQuickTextEditPrivate *self,
    QQuickTextSelection *value) {
  self->cursorSelection = value;
}

//  reads the data member QList<Node> QQuickTextEditPrivate::textNodeMap
extern "C" Q_DECL_EXPORT
QList<QQuickTextEditPrivate::Node> *ritual_get_21QQuickTextEditPrivate11textNodeMap(
    QQuickTextEditPrivate *self) {
  return &self->textNodeMap;
}

//  writes the data member QList<Node> QQuickTextEditPrivate::textNodeMap
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate11textNodeMap(
    QQuickTextEditPrivate *self,
    const QList<QQuickTextEditPrivate::Node> *value) {
  self->textNodeMap = *value;
}

//  reads the data member QList<QQuickPixmap *>
//      QQuickTextEditPrivate::pixmapsInProgress
extern "C" Q_DECL_EXPORT
QList<QQuickPixmap *> *ritual_get_21QQuickTextEditPrivate17pixmapsInProgress(
    QQuickTextEditPrivate *self) {
  return &self->pixmapsInProgress;
}

//  writes the data member QList<QQuickPixmap *>
//      QQuickTextEditPrivate::pixmapsInProgress
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate17pixmapsInProgress(
    QQuickTextEditPrivate *self,
    const QList<QQuickPixmap *> *value) {
  self->pixmapsInProgress = *value;
}

//  reads the data member int QQuickTextEditPrivate::lastSelectionStart
extern "C" Q_DECL_EXPORT
int ritual_get_21QQuickTextEditPrivate18lastSelectionStart(
    QQuickTextEditPrivate *self) {
  return self->lastSelectionStart;
}

//  writes the data member int QQuickTextEditPrivate::lastSelectionStart
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate18lastSelectionStart(
    QQuickTextEditPrivate *self,
    int value) {
  self->lastSelectionStart = value;
}

//  reads the data member int QQuickTextEditPrivate::lastSelectionEnd
extern "C" Q_DECL_EXPORT
int ritual_get_21QQuickTextEditPrivate16lastSelectionEnd(
    QQuickTextEditPrivate *self) {
  return self->lastSelectionEnd;
}

//  writes the data member int QQuickTextEditPrivate::lastSelectionEnd
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate16lastSelectionEnd(
    QQuickTextEditPrivate *self,
    int value) {
  self->lastSelectionEnd = value;
}

//  reads the data member int QQuickTextEditPrivate::lineCount
extern "C" Q_DECL_EXPORT
int ritual_get_21QQuickTextEditPrivate9lineCount(
    QQuickTextEditPrivate *self) {
  return self->lineCount;
}

//  writes the data member int QQuickTextEditPrivate::lineCount
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate9lineCount(
    QQuickTextEditPrivate *self,
    int value) {
  self->lineCount = value;
}

//  reads the data member int QQuickTextEditPrivate::firstBlockInViewport
extern "C" Q_DECL_EXPORT
int ritual_get_21QQuickTextEditPrivate20firstBlockInViewport(
    QQuickTextEditPrivate *self) {
  return self->firstBlockInViewport;
}

//  writes the data member int QQuickTextEditPrivate::firstBlockInViewport
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate20firstBlockInViewport(
    QQuickTextEditPrivate *self,
    int value) {
  self->firstBlockInViewport = value;
}

//  reads the data member int QQuickTextEditPrivate::firstBlockPastViewport
extern "C" Q_DECL_EXPORT
int ritual_get_21QQuickTextEditPrivate22firstBlockPastViewport(
    QQuickTextEditPrivate *self) {
  return self->firstBlockPastViewport;
}

//  writes the data member int QQuickTextEditPrivate::firstBlockPastViewport
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate22firstBlockPastViewport(
    QQuickTextEditPrivate *self,
    int value) {
  self->firstBlockPastViewport = value;
}

//  reads the data member int QQuickTextEditPrivate::renderedBlockCount
extern "C" Q_DECL_EXPORT
int ritual_get_21QQuickTextEditPrivate18renderedBlockCount(
    QQuickTextEditPrivate *self) {
  return self->renderedBlockCount;
}

//  writes the data member int QQuickTextEditPrivate::renderedBlockCount
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate18renderedBlockCount(
    QQuickTextEditPrivate *self,
    int value) {
  self->renderedBlockCount = value;
}

//  reads the data member QRectF QQuickTextEditPrivate::renderedRegion
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_21QQuickTextEditPrivate14renderedRegion(
    QQuickTextEditPrivate *self) {
  return &self->renderedRegion;
}

//  writes the data member QRectF QQuickTextEditPrivate::renderedRegion
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate14renderedRegion(
    QQuickTextEditPrivate *self,
    const QRectF *value) {
  self->renderedRegion = *value;
}

//  reads the data member QQuickTextEdit::HAlignment
//      QQuickTextEditPrivate::hAlign
extern "C" Q_DECL_EXPORT
QQuickTextEdit::HAlignment ritual_get_21QQuickTextEditPrivate6hAlign(
    QQuickTextEditPrivate *self) {
  return self->hAlign;
}

//  writes the data member QQuickTextEdit::HAlignment
//      QQuickTextEditPrivate::hAlign
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate6hAlign(
    QQuickTextEditPrivate *self,
    QQuickTextEdit::HAlignment value) {
  self->hAlign = value;
}

//  reads the data member QQuickTextEdit::VAlignment
//      QQuickTextEditPrivate::vAlign
extern "C" Q_DECL_EXPORT
QQuickTextEdit::VAlignment ritual_get_21QQuickTextEditPrivate6vAlign(
    QQuickTextEditPrivate *self) {
  return self->vAlign;
}

//  writes the data member QQuickTextEdit::VAlignment
//      QQuickTextEditPrivate::vAlign
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate6vAlign(
    QQuickTextEditPrivate *self,
    QQuickTextEdit::VAlignment value) {
  self->vAlign = value;
}

//  reads the data member QQuickTextEdit::TextFormat
//      QQuickTextEditPrivate::format
extern "C" Q_DECL_EXPORT
QQuickTextEdit::TextFormat ritual_get_21QQuickTextEditPrivate6format(
    QQuickTextEditPrivate *self) {
  return self->format;
}

//  writes the data member QQuickTextEdit::TextFormat
//      QQuickTextEditPrivate::format
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate6format(
    QQuickTextEditPrivate *self,
    QQuickTextEdit::TextFormat value) {
  self->format = value;
}

//  reads the data member QQuickTextEdit::WrapMode
//      QQuickTextEditPrivate::wrapMode
extern "C" Q_DECL_EXPORT
QQuickTextEdit::WrapMode ritual_get_21QQuickTextEditPrivate8wrapMode(
    QQuickTextEditPrivate *self) {
  return self->wrapMode;
}

//  writes the data member QQuickTextEdit::WrapMode
//      QQuickTextEditPrivate::wrapMode
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate8wrapMode(
    QQuickTextEditPrivate *self,
    QQuickTextEdit::WrapMode value) {
  self->wrapMode = value;
}

//  reads the data member QQuickTextEdit::RenderType
//      QQuickTextEditPrivate::renderType
extern "C" Q_DECL_EXPORT
QQuickTextEdit::RenderType ritual_get_21QQuickTextEditPrivate10renderType(
    QQuickTextEditPrivate *self) {
  return self->renderType;
}

//  writes the data member QQuickTextEdit::RenderType
//      QQuickTextEditPrivate::renderType
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate10renderType(
    QQuickTextEditPrivate *self,
    QQuickTextEdit::RenderType value) {
  self->renderType = value;
}

//  reads the data member Qt::LayoutDirection
//      QQuickTextEditPrivate::contentDirection
extern "C" Q_DECL_EXPORT
Qt::LayoutDirection ritual_get_21QQuickTextEditPrivate16contentDirection(
    QQuickTextEditPrivate *self) {
  return self->contentDirection;
}

//  writes the data member Qt::LayoutDirection
//      QQuickTextEditPrivate::contentDirection
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate16contentDirection(
    QQuickTextEditPrivate *self,
    Qt::LayoutDirection value) {
  self->contentDirection = value;
}

//  reads the data member QQuickTextEdit::SelectionMode
//      QQuickTextEditPrivate::mouseSelectionMode
extern "C" Q_DECL_EXPORT
QQuickTextEdit::SelectionMode ritual_get_21QQuickTextEditPrivate18mouseSelectionMode(
    QQuickTextEditPrivate *self) {
  return self->mouseSelectionMode;
}

//  writes the data member QQuickTextEdit::SelectionMode
//      QQuickTextEditPrivate::mouseSelectionMode
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate18mouseSelectionMode(
    QQuickTextEditPrivate *self,
    QQuickTextEdit::SelectionMode value) {
  self->mouseSelectionMode = value;
}

#if QT_CONFIG(im)
//  reads the data member Qt::InputMethodHints
//      QQuickTextEditPrivate::inputMethodHints
extern "C" Q_DECL_EXPORT
int ritual_get_21QQuickTextEditPrivate16inputMethodHints(
    QQuickTextEditPrivate *self) {
  return static_cast<int>(self->inputMethodHints.toInt());
}
#endif  // QT_CONFIG(im)

#if QT_CONFIG(im)
//  writes the data member Qt::InputMethodHints
//      QQuickTextEditPrivate::inputMethodHints
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate16inputMethodHints(
    QQuickTextEditPrivate *self,
    int value) {
  self->inputMethodHints = QFlags<Qt::InputMethodHint>::fromInt(value);
}
#endif  // QT_CONFIG(im)

//  reads the data member UpdateType QQuickTextEditPrivate::updateType
extern "C" Q_DECL_EXPORT
QQuickTextEditPrivate::UpdateType ritual_get_21QQuickTextEditPrivate10updateType(
    QQuickTextEditPrivate *self) {
  return self->updateType;
}

//  writes the data member UpdateType QQuickTextEditPrivate::updateType
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate10updateType(
    QQuickTextEditPrivate *self,
    QQuickTextEditPrivate::UpdateType value) {
  self->updateType = value;
}

//  reads the data member bool QQuickTextEditPrivate::dirty
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickTextEditPrivate5dirty(QQuickTextEditPrivate *self) {
  return self->dirty;
}

//  writes the data member bool QQuickTextEditPrivate::dirty
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate5dirty(
    QQuickTextEditPrivate *self,
    bool value) {
  self->dirty = value;
}

//  reads the data member bool QQuickTextEditPrivate::richText
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickTextEditPrivate8richText(
    QQuickTextEditPrivate *self) {
  return self->richText;
}

//  writes the data member bool QQuickTextEditPrivate::richText
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate8richText(
    QQuickTextEditPrivate *self,
    bool value) {
  self->richText = value;
}

//  reads the data member bool QQuickTextEditPrivate::cursorVisible
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickTextEditPrivate13cursorVisible(
    QQuickTextEditPrivate *self) {
  return self->cursorVisible;
}

//  writes the data member bool QQuickTextEditPrivate::cursorVisible
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate13cursorVisible(
    QQuickTextEditPrivate *self,
    bool value) {
  self->cursorVisible = value;
}

//  reads the data member bool QQuickTextEditPrivate::cursorPending
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickTextEditPrivate13cursorPending(
    QQuickTextEditPrivate *self) {
  return self->cursorPending;
}

//  writes the data member bool QQuickTextEditPrivate::cursorPending
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate13cursorPending(
    QQuickTextEditPrivate *self,
    bool value) {
  self->cursorPending = value;
}

//  reads the data member bool QQuickTextEditPrivate::focusOnPress
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickTextEditPrivate12focusOnPress(
    QQuickTextEditPrivate *self) {
  return self->focusOnPress;
}

//  writes the data member bool QQuickTextEditPrivate::focusOnPress
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate12focusOnPress(
    QQuickTextEditPrivate *self,
    bool value) {
  self->focusOnPress = value;
}

//  reads the data member bool QQuickTextEditPrivate::persistentSelection
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickTextEditPrivate19persistentSelection(
    QQuickTextEditPrivate *self) {
  return self->persistentSelection;
}

//  writes the data member bool QQuickTextEditPrivate::persistentSelection
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate19persistentSelection(
    QQuickTextEditPrivate *self,
    bool value) {
  self->persistentSelection = value;
}

//  reads the data member bool QQuickTextEditPrivate::requireImplicitWidth
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickTextEditPrivate20requireImplicitWidth(
    QQuickTextEditPrivate *self) {
  return self->requireImplicitWidth;
}

//  writes the data member bool QQuickTextEditPrivate::requireImplicitWidth
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate20requireImplicitWidth(
    QQuickTextEditPrivate *self,
    bool value) {
  self->requireImplicitWidth = value;
}

//  reads the data member bool QQuickTextEditPrivate::selectByMouse
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickTextEditPrivate13selectByMouse(
    QQuickTextEditPrivate *self) {
  return self->selectByMouse;
}

//  writes the data member bool QQuickTextEditPrivate::selectByMouse
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate13selectByMouse(
    QQuickTextEditPrivate *self,
    bool value) {
  self->selectByMouse = value;
}

//  reads the data member bool QQuickTextEditPrivate::canPaste
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickTextEditPrivate8canPaste(
    QQuickTextEditPrivate *self) {
  return self->canPaste;
}

//  writes the data member bool QQuickTextEditPrivate::canPaste
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate8canPaste(
    QQuickTextEditPrivate *self,
    bool value) {
  self->canPaste = value;
}

//  reads the data member bool QQuickTextEditPrivate::canPasteValid
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickTextEditPrivate13canPasteValid(
    QQuickTextEditPrivate *self) {
  return self->canPasteValid;
}

//  writes the data member bool QQuickTextEditPrivate::canPasteValid
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate13canPasteValid(
    QQuickTextEditPrivate *self,
    bool value) {
  self->canPasteValid = value;
}

//  reads the data member bool QQuickTextEditPrivate::hAlignImplicit
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickTextEditPrivate14hAlignImplicit(
    QQuickTextEditPrivate *self) {
  return self->hAlignImplicit;
}

//  writes the data member bool QQuickTextEditPrivate::hAlignImplicit
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate14hAlignImplicit(
    QQuickTextEditPrivate *self,
    bool value) {
  self->hAlignImplicit = value;
}

//  reads the data member bool QQuickTextEditPrivate::textCached
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickTextEditPrivate10textCached(
    QQuickTextEditPrivate *self) {
  return self->textCached;
}

//  writes the data member bool QQuickTextEditPrivate::textCached
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate10textCached(
    QQuickTextEditPrivate *self,
    bool value) {
  self->textCached = value;
}

//  reads the data member bool QQuickTextEditPrivate::inLayout
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickTextEditPrivate8inLayout(
    QQuickTextEditPrivate *self) {
  return self->inLayout;
}

//  writes the data member bool QQuickTextEditPrivate::inLayout
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate8inLayout(
    QQuickTextEditPrivate *self,
    bool value) {
  self->inLayout = value;
}

//  reads the data member bool QQuickTextEditPrivate::selectByKeyboard
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickTextEditPrivate16selectByKeyboard(
    QQuickTextEditPrivate *self) {
  return self->selectByKeyboard;
}

//  writes the data member bool QQuickTextEditPrivate::selectByKeyboard
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate16selectByKeyboard(
    QQuickTextEditPrivate *self,
    bool value) {
  self->selectByKeyboard = value;
}

//  reads the data member bool QQuickTextEditPrivate::selectByKeyboardSet
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickTextEditPrivate19selectByKeyboardSet(
    QQuickTextEditPrivate *self) {
  return self->selectByKeyboardSet;
}

//  writes the data member bool QQuickTextEditPrivate::selectByKeyboardSet
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate19selectByKeyboardSet(
    QQuickTextEditPrivate *self,
    bool value) {
  self->selectByKeyboardSet = value;
}

//  reads the data member bool QQuickTextEditPrivate::hadSelection
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickTextEditPrivate12hadSelection(
    QQuickTextEditPrivate *self) {
  return self->hadSelection;
}

//  writes the data member bool QQuickTextEditPrivate::hadSelection
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate12hadSelection(
    QQuickTextEditPrivate *self,
    bool value) {
  self->hadSelection = value;
}

//  reads the data member bool QQuickTextEditPrivate::markdownText
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickTextEditPrivate12markdownText(
    QQuickTextEditPrivate *self) {
  return self->markdownText;
}

//  writes the data member bool QQuickTextEditPrivate::markdownText
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate12markdownText(
    QQuickTextEditPrivate *self,
    bool value) {
  self->markdownText = value;
}

//  reads the data member bool QQuickTextEditPrivate::inResize
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickTextEditPrivate8inResize(
    QQuickTextEditPrivate *self) {
  return self->inResize;
}

//  writes the data member bool QQuickTextEditPrivate::inResize
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate8inResize(
    QQuickTextEditPrivate *self,
    bool value) {
  self->inResize = value;
}

//  reads the data member bool QQuickTextEditPrivate::ownsDocument
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickTextEditPrivate12ownsDocument(
    QQuickTextEditPrivate *self) {
  return self->ownsDocument;
}

//  writes the data member bool QQuickTextEditPrivate::ownsDocument
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate12ownsDocument(
    QQuickTextEditPrivate *self,
    bool value) {
  self->ownsDocument = value;
}

//  reads the data member bool
//      QQuickTextEditPrivate::containsUnscalableGlyphs
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickTextEditPrivate24containsUnscalableGlyphs(
    QQuickTextEditPrivate *self) {
  return self->containsUnscalableGlyphs;
}

//  writes the data member bool
//      QQuickTextEditPrivate::containsUnscalableGlyphs
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickTextEditPrivate24containsUnscalableGlyphs(
    QQuickTextEditPrivate *self,
    bool value) {
  self->containsUnscalableGlyphs = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickTextEditPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickTextEditPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickTextEditPrivate>());
}
