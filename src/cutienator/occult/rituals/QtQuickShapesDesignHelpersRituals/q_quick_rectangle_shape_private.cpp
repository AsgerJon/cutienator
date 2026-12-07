//  Written by dev_tooling.RitualGenerator from the records of QtQuickShapesD
//  esignHelpers/6.12.0/QtQuickShapesDesignHelpers/private/qquickrectanglesha
//  pe_p_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtQuickShapesDesignHelpers/private/qquickshapesdesignhelpersglobal_p.h>
#include <QtQuickShapesDesignHelpers/QtQuickShapesDesignHelpers>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickShapesDesignHelpers/private/qquickrectangleshape_p.h>
#include <QtQuickShapesDesignHelpers/private/qquickrectangleshape_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QQuickRectangleShapePrivate that Python can take functions over in. Every QQuickRectangleShapePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef qreal (*CuteQQuickRectangleShapePrivateCall0)(const void *, int *);
typedef qreal (*CuteQQuickRectangleShapePrivateCall1)(const void *, int *);
typedef void (*CuteQQuickRectangleShapePrivateCall2)(const void *, QQuickPointerHandler *, int *);
typedef void (*CuteQQuickRectangleShapePrivateCall3)(const void *, QQuickPointerHandler *, int *);
typedef void * (*CuteQQuickRectangleShapePrivateCall4)(const void *, const QMetaObject *, int *);
typedef void (*CuteQQuickRectangleShapePrivateCall5)(const void *, QQuickItem *, bool, int *);
typedef bool (*CuteQQuickRectangleShapePrivateCall6)(const void *, int, int *);
typedef void (*CuteQQuickRectangleShapePrivateCall7)(const void *, int *);
typedef void (*CuteQQuickRectangleShapePrivateCall8)(const void *, int *);
#if QT_CONFIG(accessibility)
typedef int (*CuteQQuickRectangleShapePrivateCall9)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
typedef bool (*CuteQQuickRectangleShapePrivateCall10)(const void *, QQuickItem *, int *);
typedef bool (*CuteQQuickRectangleShapePrivateCall11)(const void *, QPointerEvent *, bool, int *);
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef bool (*CuteQQuickRectangleShapePrivateCall12)(const void *, QContextMenuEvent *, int *);
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef void (*CuteQQuickRectangleShapePrivateCall13)(const void *, bool, int *);
typedef void * (*CuteQQuickRectangleShapePrivateCall14)(const void *, int *);
typedef void (*CuteQQuickRectangleShapePrivateCall15)(const void *, int *);
typedef void (*CuteQQuickRectangleShapePrivateCall16)(const void *, int *);
typedef void (*CuteQQuickRectangleShapePrivateCall17)(const void *, int, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickRectangleShapePrivateCall18)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickRectangleShapePrivate : public QQuickRectangleShapePrivate {
public:
  using QQuickRectangleShapePrivate::QQuickRectangleShapePrivate;
  void *taken[19] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate16getImplicitWidthEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate17getImplicitHeightEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate17addPointerHandlerEP20QQuickPointerHandler")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate20removePointerHandlerEP20QQuickPointerHandler")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate33attachedPropertyPropagator_parentEPK11QMetaObject")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate25registerAsContainmentMaskEP10QQuickItemb")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate24setLastFocusChangeReasonEN2Qt11FocusReasonE")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate20implicitWidthChangedEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate21implicitHeightChangedEv")) {
      taken[8] = call;
      return true;
    }
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate14accessibleRoleEv")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate16transformChangedEP10QQuickItem")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate18handlePointerEventEP13QPointerEventb")) {
      taken[11] = call;
      return true;
    }
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate22handleContextMenuEventEP17QContextMenuEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate10setVisibleEb")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate19createTransformNodeEv")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate12mirrorChangeEv")) {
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

  //  qreal QQuickShapePrivate::getImplicitWidth() const
  qreal getImplicitWidth() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickRectangleShapePrivateCall0 call = reinterpret_cast<CuteQQuickRectangleShapePrivateCall0>(taken[0]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return QQuickShapePrivate::getImplicitWidth();
  }

  //  qreal QQuickShapePrivate::getImplicitHeight() const
  qreal getImplicitHeight() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickRectangleShapePrivateCall1 call = reinterpret_cast<CuteQQuickRectangleShapePrivateCall1>(taken[1]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return QQuickShapePrivate::getImplicitHeight();
  }

  //  void QQuickItemPrivate::addPointerHandler(QQuickPointerHandler *h)
  void addPointerHandler(QQuickPointerHandler *h) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickRectangleShapePrivateCall2 call = reinterpret_cast<CuteQQuickRectangleShapePrivateCall2>(taken[2]);
      call(this, h, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::addPointerHandler(h);
  }

  //  void QQuickItemPrivate::removePointerHandler(QQuickPointerHandler *h)
  void removePointerHandler(QQuickPointerHandler *h) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuickRectangleShapePrivateCall3 call = reinterpret_cast<CuteQQuickRectangleShapePrivateCall3>(taken[3]);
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
    if (taken[4]) {
      int handled = 0;
      CuteQQuickRectangleShapePrivateCall4 call = reinterpret_cast<CuteQQuickRectangleShapePrivateCall4>(taken[4]);
      void * given = call(this, attachedType, &handled);
      if (handled) return static_cast<QtPrivate::QQuickAttachedPropertyPropagator *>(given);
    }
    return QQuickItemPrivate::attachedPropertyPropagator_parent(attachedType);
  }

  //  void QQuickItemPrivate::registerAsContainmentMask(QQuickItem *a0,
  //      bool a1)
  void registerAsContainmentMask(QQuickItem *a0, bool a1) override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuickRectangleShapePrivateCall5 call = reinterpret_cast<CuteQQuickRectangleShapePrivateCall5>(taken[5]);
      call(this, a0, a1, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::registerAsContainmentMask(a0, a1);
  }

  //  bool QQuickItemPrivate::setLastFocusChangeReason(Qt::FocusReason
  //      reason)
  bool setLastFocusChangeReason(Qt::FocusReason reason) override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuickRectangleShapePrivateCall6 call = reinterpret_cast<CuteQQuickRectangleShapePrivateCall6>(taken[6]);
      bool given = call(this, static_cast<int>(reason), &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::setLastFocusChangeReason(reason);
  }

  //  void QQuickItemPrivate::implicitWidthChanged()
  void implicitWidthChanged() override {
    if (taken[7]) {
      int handled = 0;
      CuteQQuickRectangleShapePrivateCall7 call = reinterpret_cast<CuteQQuickRectangleShapePrivateCall7>(taken[7]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::implicitWidthChanged();
  }

  //  void QQuickItemPrivate::implicitHeightChanged()
  void implicitHeightChanged() override {
    if (taken[8]) {
      int handled = 0;
      CuteQQuickRectangleShapePrivateCall8 call = reinterpret_cast<CuteQQuickRectangleShapePrivateCall8>(taken[8]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::implicitHeightChanged();
  }

#if QT_CONFIG(accessibility)
  //  QAccessible::Role QQuickItemPrivate::accessibleRole() const
  QAccessible::Role accessibleRole() const override {
    if (taken[9]) {
      int handled = 0;
      CuteQQuickRectangleShapePrivateCall9 call = reinterpret_cast<CuteQQuickRectangleShapePrivateCall9>(taken[9]);
      int given = call(this, &handled);
      if (handled) return static_cast<QAccessible::Role>(given);
    }
    return QQuickItemPrivate::accessibleRole();
  }
#endif  // QT_CONFIG(accessibility)

  //  bool QQuickItemPrivate::transformChanged(QQuickItem *transformedItem)
  bool transformChanged(QQuickItem *transformedItem) override {
    if (taken[10]) {
      int handled = 0;
      CuteQQuickRectangleShapePrivateCall10 call = reinterpret_cast<CuteQQuickRectangleShapePrivateCall10>(taken[10]);
      bool given = call(this, transformedItem, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::transformChanged(transformedItem);
  }

  //  bool QQuickItemPrivate::handlePointerEvent(QPointerEvent *a0, bool
  //      avoidGrabbers)
  bool handlePointerEvent(QPointerEvent *a0, bool avoidGrabbers) override {
    if (taken[11]) {
      int handled = 0;
      CuteQQuickRectangleShapePrivateCall11 call = reinterpret_cast<CuteQQuickRectangleShapePrivateCall11>(taken[11]);
      bool given = call(this, a0, avoidGrabbers, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::handlePointerEvent(a0, avoidGrabbers);
  }

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
  //  bool QQuickItemPrivate::handleContextMenuEvent(QContextMenuEvent
  //      *event)
  bool handleContextMenuEvent(QContextMenuEvent *event) override {
    if (taken[12]) {
      int handled = 0;
      CuteQQuickRectangleShapePrivateCall12 call = reinterpret_cast<CuteQQuickRectangleShapePrivateCall12>(taken[12]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::handleContextMenuEvent(event);
  }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

  //  void QQuickItemPrivate::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[13]) {
      int handled = 0;
      CuteQQuickRectangleShapePrivateCall13 call = reinterpret_cast<CuteQQuickRectangleShapePrivateCall13>(taken[13]);
      call(this, visible, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::setVisible(visible);
  }

  //  QSGTransformNode *QQuickItemPrivate::createTransformNode()
  QSGTransformNode *createTransformNode() override {
    if (taken[14]) {
      int handled = 0;
      CuteQQuickRectangleShapePrivateCall14 call = reinterpret_cast<CuteQQuickRectangleShapePrivateCall14>(taken[14]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QSGTransformNode *>(given);
    }
    return QQuickItemPrivate::createTransformNode();
  }

  //  void QQuickItemPrivate::mirrorChange()
  void mirrorChange() override {
    if (taken[15]) {
      int handled = 0;
      CuteQQuickRectangleShapePrivateCall15 call = reinterpret_cast<CuteQQuickRectangleShapePrivateCall15>(taken[15]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::mirrorChange();
  }

  //  void QQuickItemPrivate::updatePolish()
  void updatePolish() override {
    if (taken[16]) {
      int handled = 0;
      CuteQQuickRectangleShapePrivateCall16 call = reinterpret_cast<CuteQQuickRectangleShapePrivateCall16>(taken[16]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::updatePolish();
  }

  //  void QQuickItemPrivate::dumpItemTree(int indent) const
  void dumpItemTree(int indent) const override {
    if (taken[17]) {
      int handled = 0;
      CuteQQuickRectangleShapePrivateCall17 call = reinterpret_cast<CuteQQuickRectangleShapePrivateCall17>(taken[17]);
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
      CuteQQuickRectangleShapePrivateCall18 call = reinterpret_cast<CuteQQuickRectangleShapePrivateCall18>(taken[18]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickRectangleShape *QQuickRectangleShapePrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickRectangleShape *ritual_ZN27QQuickRectangleShapePrivate6q_funcEv(
    QQuickRectangleShapePrivate *self) {
  return self->q_func();
}

//  const QQuickRectangleShape *QQuickRectangleShapePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickRectangleShape *ritual_ZNK27QQuickRectangleShapePrivate6q_funcEv(
    const QQuickRectangleShapePrivate *self) {
  return self->q_func();
}

//  QQuickRectangleShapePrivate::QQuickRectangleShapePrivate()
extern "C" Q_DECL_EXPORT
QQuickRectangleShapePrivate *ritual_ZN27QQuickRectangleShapePrivateC1Ev() {
  return new CuteQQuickRectangleShapePrivate();
}

//  QQuickRectangleShapePrivate
//      *QQuickRectangleShapePrivate::get(QQuickRectangleShape *p)
extern "C" Q_DECL_EXPORT
QQuickRectangleShapePrivate *ritual_ZN27QQuickRectangleShapePrivate3getEP20QQuickRectangleShape(
    QQuickRectangleShape *p) {
  return QQuickRectangleShapePrivate::get(p);
}

//  void QQuickRectangleShapePrivate::setTopLeftRadius(int topLeftRadius,
//      QQml::PropertyUtils::State propertyState)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickRectangleShapePrivate16setTopLeftRadiusEiN4QQml13PropertyUtils5StateE(
    QQuickRectangleShapePrivate *self,
    int topLeftRadius,
    QQml::PropertyUtils::State propertyState) {
  self->setTopLeftRadius(topLeftRadius, propertyState);
}

//  void QQuickRectangleShapePrivate::setTopRightRadius(int topRightRadius,
//      QQml::PropertyUtils::State propertyState)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickRectangleShapePrivate17setTopRightRadiusEiN4QQml13PropertyUtils5StateE(
    QQuickRectangleShapePrivate *self,
    int topRightRadius,
    QQml::PropertyUtils::State propertyState) {
  self->setTopRightRadius(topRightRadius, propertyState);
}

//  void QQuickRectangleShapePrivate::setBottomLeftRadius(int
//      bottomLeftRadius, QQml::PropertyUtils::State propertyState)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickRectangleShapePrivate19setBottomLeftRadiusEiN4QQml13PropertyUtils5StateE(
    QQuickRectangleShapePrivate *self,
    int bottomLeftRadius,
    QQml::PropertyUtils::State propertyState) {
  self->setBottomLeftRadius(bottomLeftRadius, propertyState);
}

//  void QQuickRectangleShapePrivate::setBottomRightRadius(int
//      bottomRightRadius, QQml::PropertyUtils::State propertyState)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickRectangleShapePrivate20setBottomRightRadiusEiN4QQml13PropertyUtils5StateE(
    QQuickRectangleShapePrivate *self,
    int bottomRightRadius,
    QQml::PropertyUtils::State propertyState) {
  self->setBottomRightRadius(bottomRightRadius, propertyState);
}

//  void QQuickRectangleShapePrivate::setTopLeftBevel(bool topLeftBevel,
//      QQml::PropertyUtils::State propertyState)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickRectangleShapePrivate15setTopLeftBevelEbN4QQml13PropertyUtils5StateE(
    QQuickRectangleShapePrivate *self,
    bool topLeftBevel,
    QQml::PropertyUtils::State propertyState) {
  self->setTopLeftBevel(topLeftBevel, propertyState);
}

//  void QQuickRectangleShapePrivate::setTopRightBevel(bool topRightBevel,
//      QQml::PropertyUtils::State propertyState)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickRectangleShapePrivate16setTopRightBevelEbN4QQml13PropertyUtils5StateE(
    QQuickRectangleShapePrivate *self,
    bool topRightBevel,
    QQml::PropertyUtils::State propertyState) {
  self->setTopRightBevel(topRightBevel, propertyState);
}

//  void QQuickRectangleShapePrivate::setBottomLeftBevel(bool
//      bottomLeftBevel, QQml::PropertyUtils::State propertyState)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickRectangleShapePrivate18setBottomLeftBevelEbN4QQml13PropertyUtils5StateE(
    QQuickRectangleShapePrivate *self,
    bool bottomLeftBevel,
    QQml::PropertyUtils::State propertyState) {
  self->setBottomLeftBevel(bottomLeftBevel, propertyState);
}

//  void QQuickRectangleShapePrivate::setBottomRightBevel(bool
//      bottomRightBevel, QQml::PropertyUtils::State propertyState)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickRectangleShapePrivate19setBottomRightBevelEbN4QQml13PropertyUtils5StateE(
    QQuickRectangleShapePrivate *self,
    bool bottomRightBevel,
    QQml::PropertyUtils::State propertyState) {
  self->setBottomRightBevel(bottomRightBevel, propertyState);
}

//  void QQuickRectangleShapePrivate::maybeUpdateElements()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickRectangleShapePrivate19maybeUpdateElementsEv(
    QQuickRectangleShapePrivate *self) {
  self->maybeUpdateElements();
}

//  void QQuickRectangleShapePrivate::calculateIndependentRadii()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QQuickRectangleShapePrivate25calculateIndependentRadiiEv(
    QQuickRectangleShapePrivate *self) {
  self->calculateIndependentRadii();
}

//  a Python function taken by a CuteQQuickRectangleShapePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickRectangleShapePrivate(
    QQuickRectangleShapePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickRectangleShapePrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QQuickShapePath *
//      QQuickRectangleShapePrivate::shapePath
extern "C" Q_DECL_EXPORT
QQuickShapePath *ritual_get_27QQuickRectangleShapePrivate9shapePath(
    QQuickRectangleShapePrivate *self) {
  return self->shapePath;
}

//  writes the data member QQuickShapePath *
//      QQuickRectangleShapePrivate::shapePath
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate9shapePath(
    QQuickRectangleShapePrivate *self,
    QQuickShapePath *value) {
  self->shapePath = value;
}

//  reads the data member QQuickPathLine *
//      QQuickRectangleShapePrivate::topPathLine
extern "C" Q_DECL_EXPORT
QQuickPathLine *ritual_get_27QQuickRectangleShapePrivate11topPathLine(
    QQuickRectangleShapePrivate *self) {
  return self->topPathLine;
}

//  writes the data member QQuickPathLine *
//      QQuickRectangleShapePrivate::topPathLine
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate11topPathLine(
    QQuickRectangleShapePrivate *self,
    QQuickPathLine *value) {
  self->topPathLine = value;
}

//  reads the data member QQuickPathMove *
//      QQuickRectangleShapePrivate::topPathMove
extern "C" Q_DECL_EXPORT
QQuickPathMove *ritual_get_27QQuickRectangleShapePrivate11topPathMove(
    QQuickRectangleShapePrivate *self) {
  return self->topPathMove;
}

//  writes the data member QQuickPathMove *
//      QQuickRectangleShapePrivate::topPathMove
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate11topPathMove(
    QQuickRectangleShapePrivate *self,
    QQuickPathMove *value) {
  self->topPathMove = value;
}

//  reads the data member QQuickPathArc *
//      QQuickRectangleShapePrivate::topRightPathArc
extern "C" Q_DECL_EXPORT
QQuickPathArc *ritual_get_27QQuickRectangleShapePrivate15topRightPathArc(
    QQuickRectangleShapePrivate *self) {
  return self->topRightPathArc;
}

//  writes the data member QQuickPathArc *
//      QQuickRectangleShapePrivate::topRightPathArc
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate15topRightPathArc(
    QQuickRectangleShapePrivate *self,
    QQuickPathArc *value) {
  self->topRightPathArc = value;
}

//  reads the data member QQuickPathLine *
//      QQuickRectangleShapePrivate::rightPathLine
extern "C" Q_DECL_EXPORT
QQuickPathLine *ritual_get_27QQuickRectangleShapePrivate13rightPathLine(
    QQuickRectangleShapePrivate *self) {
  return self->rightPathLine;
}

//  writes the data member QQuickPathLine *
//      QQuickRectangleShapePrivate::rightPathLine
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate13rightPathLine(
    QQuickRectangleShapePrivate *self,
    QQuickPathLine *value) {
  self->rightPathLine = value;
}

//  reads the data member QQuickPathMove *
//      QQuickRectangleShapePrivate::rightPathMove
extern "C" Q_DECL_EXPORT
QQuickPathMove *ritual_get_27QQuickRectangleShapePrivate13rightPathMove(
    QQuickRectangleShapePrivate *self) {
  return self->rightPathMove;
}

//  writes the data member QQuickPathMove *
//      QQuickRectangleShapePrivate::rightPathMove
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate13rightPathMove(
    QQuickRectangleShapePrivate *self,
    QQuickPathMove *value) {
  self->rightPathMove = value;
}

//  reads the data member QQuickPathArc *
//      QQuickRectangleShapePrivate::bottomRightPathArc
extern "C" Q_DECL_EXPORT
QQuickPathArc *ritual_get_27QQuickRectangleShapePrivate18bottomRightPathArc(
    QQuickRectangleShapePrivate *self) {
  return self->bottomRightPathArc;
}

//  writes the data member QQuickPathArc *
//      QQuickRectangleShapePrivate::bottomRightPathArc
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate18bottomRightPathArc(
    QQuickRectangleShapePrivate *self,
    QQuickPathArc *value) {
  self->bottomRightPathArc = value;
}

//  reads the data member QQuickPathLine *
//      QQuickRectangleShapePrivate::bottomPathLine
extern "C" Q_DECL_EXPORT
QQuickPathLine *ritual_get_27QQuickRectangleShapePrivate14bottomPathLine(
    QQuickRectangleShapePrivate *self) {
  return self->bottomPathLine;
}

//  writes the data member QQuickPathLine *
//      QQuickRectangleShapePrivate::bottomPathLine
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate14bottomPathLine(
    QQuickRectangleShapePrivate *self,
    QQuickPathLine *value) {
  self->bottomPathLine = value;
}

//  reads the data member QQuickPathMove *
//      QQuickRectangleShapePrivate::bottomPathMove
extern "C" Q_DECL_EXPORT
QQuickPathMove *ritual_get_27QQuickRectangleShapePrivate14bottomPathMove(
    QQuickRectangleShapePrivate *self) {
  return self->bottomPathMove;
}

//  writes the data member QQuickPathMove *
//      QQuickRectangleShapePrivate::bottomPathMove
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate14bottomPathMove(
    QQuickRectangleShapePrivate *self,
    QQuickPathMove *value) {
  self->bottomPathMove = value;
}

//  reads the data member QQuickPathArc *
//      QQuickRectangleShapePrivate::bottomLeftPathArc
extern "C" Q_DECL_EXPORT
QQuickPathArc *ritual_get_27QQuickRectangleShapePrivate17bottomLeftPathArc(
    QQuickRectangleShapePrivate *self) {
  return self->bottomLeftPathArc;
}

//  writes the data member QQuickPathArc *
//      QQuickRectangleShapePrivate::bottomLeftPathArc
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate17bottomLeftPathArc(
    QQuickRectangleShapePrivate *self,
    QQuickPathArc *value) {
  self->bottomLeftPathArc = value;
}

//  reads the data member QQuickPathLine *
//      QQuickRectangleShapePrivate::leftPathLine
extern "C" Q_DECL_EXPORT
QQuickPathLine *ritual_get_27QQuickRectangleShapePrivate12leftPathLine(
    QQuickRectangleShapePrivate *self) {
  return self->leftPathLine;
}

//  writes the data member QQuickPathLine *
//      QQuickRectangleShapePrivate::leftPathLine
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate12leftPathLine(
    QQuickRectangleShapePrivate *self,
    QQuickPathLine *value) {
  self->leftPathLine = value;
}

//  reads the data member QQuickPathArc *
//      QQuickRectangleShapePrivate::topLeftPathArc
extern "C" Q_DECL_EXPORT
QQuickPathArc *ritual_get_27QQuickRectangleShapePrivate14topLeftPathArc(
    QQuickRectangleShapePrivate *self) {
  return self->topLeftPathArc;
}

//  writes the data member QQuickPathArc *
//      QQuickRectangleShapePrivate::topLeftPathArc
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate14topLeftPathArc(
    QQuickRectangleShapePrivate *self,
    QQuickPathArc *value) {
  self->topLeftPathArc = value;
}

//  reads the data member int QQuickRectangleShapePrivate::radius
extern "C" Q_DECL_EXPORT
int ritual_get_27QQuickRectangleShapePrivate6radius(
    QQuickRectangleShapePrivate *self) {
  return self->radius;
}

//  writes the data member int QQuickRectangleShapePrivate::radius
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate6radius(
    QQuickRectangleShapePrivate *self,
    int value) {
  self->radius = value;
}

//  reads the data member int QQuickRectangleShapePrivate::topLeftRadius
extern "C" Q_DECL_EXPORT
int ritual_get_27QQuickRectangleShapePrivate13topLeftRadius(
    QQuickRectangleShapePrivate *self) {
  return self->topLeftRadius;
}

//  writes the data member int QQuickRectangleShapePrivate::topLeftRadius
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate13topLeftRadius(
    QQuickRectangleShapePrivate *self,
    int value) {
  self->topLeftRadius = value;
}

//  reads the data member int QQuickRectangleShapePrivate::topRightRadius
extern "C" Q_DECL_EXPORT
int ritual_get_27QQuickRectangleShapePrivate14topRightRadius(
    QQuickRectangleShapePrivate *self) {
  return self->topRightRadius;
}

//  writes the data member int QQuickRectangleShapePrivate::topRightRadius
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate14topRightRadius(
    QQuickRectangleShapePrivate *self,
    int value) {
  self->topRightRadius = value;
}

//  reads the data member int QQuickRectangleShapePrivate::bottomLeftRadius
extern "C" Q_DECL_EXPORT
int ritual_get_27QQuickRectangleShapePrivate16bottomLeftRadius(
    QQuickRectangleShapePrivate *self) {
  return self->bottomLeftRadius;
}

//  writes the data member int QQuickRectangleShapePrivate::bottomLeftRadius
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate16bottomLeftRadius(
    QQuickRectangleShapePrivate *self,
    int value) {
  self->bottomLeftRadius = value;
}

//  reads the data member int QQuickRectangleShapePrivate::bottomRightRadius
extern "C" Q_DECL_EXPORT
int ritual_get_27QQuickRectangleShapePrivate17bottomRightRadius(
    QQuickRectangleShapePrivate *self) {
  return self->bottomRightRadius;
}

//  writes the data member int QQuickRectangleShapePrivate::bottomRightRadius
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate17bottomRightRadius(
    QQuickRectangleShapePrivate *self,
    int value) {
  self->bottomRightRadius = value;
}

//  reads the data member int
//      QQuickRectangleShapePrivate::effectiveTopLeftRadius
extern "C" Q_DECL_EXPORT
int ritual_get_27QQuickRectangleShapePrivate22effectiveTopLeftRadius(
    QQuickRectangleShapePrivate *self) {
  return self->effectiveTopLeftRadius;
}

//  writes the data member int
//      QQuickRectangleShapePrivate::effectiveTopLeftRadius
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate22effectiveTopLeftRadius(
    QQuickRectangleShapePrivate *self,
    int value) {
  self->effectiveTopLeftRadius = value;
}

//  reads the data member int
//      QQuickRectangleShapePrivate::effectiveTopRightRadius
extern "C" Q_DECL_EXPORT
int ritual_get_27QQuickRectangleShapePrivate23effectiveTopRightRadius(
    QQuickRectangleShapePrivate *self) {
  return self->effectiveTopRightRadius;
}

//  writes the data member int
//      QQuickRectangleShapePrivate::effectiveTopRightRadius
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate23effectiveTopRightRadius(
    QQuickRectangleShapePrivate *self,
    int value) {
  self->effectiveTopRightRadius = value;
}

//  reads the data member int
//      QQuickRectangleShapePrivate::effectiveBottomLeftRadius
extern "C" Q_DECL_EXPORT
int ritual_get_27QQuickRectangleShapePrivate25effectiveBottomLeftRadius(
    QQuickRectangleShapePrivate *self) {
  return self->effectiveBottomLeftRadius;
}

//  writes the data member int
//      QQuickRectangleShapePrivate::effectiveBottomLeftRadius
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate25effectiveBottomLeftRadius(
    QQuickRectangleShapePrivate *self,
    int value) {
  self->effectiveBottomLeftRadius = value;
}

//  reads the data member int
//      QQuickRectangleShapePrivate::effectiveBottomRightRadius
extern "C" Q_DECL_EXPORT
int ritual_get_27QQuickRectangleShapePrivate26effectiveBottomRightRadius(
    QQuickRectangleShapePrivate *self) {
  return self->effectiveBottomRightRadius;
}

//  writes the data member int
//      QQuickRectangleShapePrivate::effectiveBottomRightRadius
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate26effectiveBottomRightRadius(
    QQuickRectangleShapePrivate *self,
    int value) {
  self->effectiveBottomRightRadius = value;
}

//  reads the data member bool
//      QQuickRectangleShapePrivate::explicitTopLeftRadius
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickRectangleShapePrivate21explicitTopLeftRadius(
    QQuickRectangleShapePrivate *self) {
  return self->explicitTopLeftRadius;
}

//  writes the data member bool
//      QQuickRectangleShapePrivate::explicitTopLeftRadius
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate21explicitTopLeftRadius(
    QQuickRectangleShapePrivate *self,
    bool value) {
  self->explicitTopLeftRadius = value;
}

//  reads the data member bool
//      QQuickRectangleShapePrivate::explicitTopRightRadius
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickRectangleShapePrivate22explicitTopRightRadius(
    QQuickRectangleShapePrivate *self) {
  return self->explicitTopRightRadius;
}

//  writes the data member bool
//      QQuickRectangleShapePrivate::explicitTopRightRadius
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate22explicitTopRightRadius(
    QQuickRectangleShapePrivate *self,
    bool value) {
  self->explicitTopRightRadius = value;
}

//  reads the data member bool
//      QQuickRectangleShapePrivate::explicitBottomLeftRadius
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickRectangleShapePrivate24explicitBottomLeftRadius(
    QQuickRectangleShapePrivate *self) {
  return self->explicitBottomLeftRadius;
}

//  writes the data member bool
//      QQuickRectangleShapePrivate::explicitBottomLeftRadius
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate24explicitBottomLeftRadius(
    QQuickRectangleShapePrivate *self,
    bool value) {
  self->explicitBottomLeftRadius = value;
}

//  reads the data member bool
//      QQuickRectangleShapePrivate::explicitBottomRightRadius
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickRectangleShapePrivate25explicitBottomRightRadius(
    QQuickRectangleShapePrivate *self) {
  return self->explicitBottomRightRadius;
}

//  writes the data member bool
//      QQuickRectangleShapePrivate::explicitBottomRightRadius
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate25explicitBottomRightRadius(
    QQuickRectangleShapePrivate *self,
    bool value) {
  self->explicitBottomRightRadius = value;
}

//  reads the data member bool QQuickRectangleShapePrivate::drawTop
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickRectangleShapePrivate7drawTop(
    QQuickRectangleShapePrivate *self) {
  return self->drawTop;
}

//  writes the data member bool QQuickRectangleShapePrivate::drawTop
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate7drawTop(
    QQuickRectangleShapePrivate *self,
    bool value) {
  self->drawTop = value;
}

//  reads the data member bool QQuickRectangleShapePrivate::drawRight
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickRectangleShapePrivate9drawRight(
    QQuickRectangleShapePrivate *self) {
  return self->drawRight;
}

//  writes the data member bool QQuickRectangleShapePrivate::drawRight
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate9drawRight(
    QQuickRectangleShapePrivate *self,
    bool value) {
  self->drawRight = value;
}

//  reads the data member bool QQuickRectangleShapePrivate::drawBottom
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickRectangleShapePrivate10drawBottom(
    QQuickRectangleShapePrivate *self) {
  return self->drawBottom;
}

//  writes the data member bool QQuickRectangleShapePrivate::drawBottom
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate10drawBottom(
    QQuickRectangleShapePrivate *self,
    bool value) {
  self->drawBottom = value;
}

//  reads the data member bool QQuickRectangleShapePrivate::drawLeft
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickRectangleShapePrivate8drawLeft(
    QQuickRectangleShapePrivate *self) {
  return self->drawLeft;
}

//  writes the data member bool QQuickRectangleShapePrivate::drawLeft
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate8drawLeft(
    QQuickRectangleShapePrivate *self,
    bool value) {
  self->drawLeft = value;
}

//  reads the data member bool QQuickRectangleShapePrivate::bevel
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickRectangleShapePrivate5bevel(
    QQuickRectangleShapePrivate *self) {
  return self->bevel;
}

//  writes the data member bool QQuickRectangleShapePrivate::bevel
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate5bevel(
    QQuickRectangleShapePrivate *self,
    bool value) {
  self->bevel = value;
}

//  reads the data member bool QQuickRectangleShapePrivate::topLeftBevel
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickRectangleShapePrivate12topLeftBevel(
    QQuickRectangleShapePrivate *self) {
  return self->topLeftBevel;
}

//  writes the data member bool QQuickRectangleShapePrivate::topLeftBevel
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate12topLeftBevel(
    QQuickRectangleShapePrivate *self,
    bool value) {
  self->topLeftBevel = value;
}

//  reads the data member bool QQuickRectangleShapePrivate::topRightBevel
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickRectangleShapePrivate13topRightBevel(
    QQuickRectangleShapePrivate *self) {
  return self->topRightBevel;
}

//  writes the data member bool QQuickRectangleShapePrivate::topRightBevel
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate13topRightBevel(
    QQuickRectangleShapePrivate *self,
    bool value) {
  self->topRightBevel = value;
}

//  reads the data member bool QQuickRectangleShapePrivate::bottomLeftBevel
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickRectangleShapePrivate15bottomLeftBevel(
    QQuickRectangleShapePrivate *self) {
  return self->bottomLeftBevel;
}

//  writes the data member bool QQuickRectangleShapePrivate::bottomLeftBevel
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate15bottomLeftBevel(
    QQuickRectangleShapePrivate *self,
    bool value) {
  self->bottomLeftBevel = value;
}

//  reads the data member bool QQuickRectangleShapePrivate::bottomRightBevel
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickRectangleShapePrivate16bottomRightBevel(
    QQuickRectangleShapePrivate *self) {
  return self->bottomRightBevel;
}

//  writes the data member bool QQuickRectangleShapePrivate::bottomRightBevel
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate16bottomRightBevel(
    QQuickRectangleShapePrivate *self,
    bool value) {
  self->bottomRightBevel = value;
}

//  reads the data member bool
//      QQuickRectangleShapePrivate::explicitTopLeftBevel
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickRectangleShapePrivate20explicitTopLeftBevel(
    QQuickRectangleShapePrivate *self) {
  return self->explicitTopLeftBevel;
}

//  writes the data member bool
//      QQuickRectangleShapePrivate::explicitTopLeftBevel
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate20explicitTopLeftBevel(
    QQuickRectangleShapePrivate *self,
    bool value) {
  self->explicitTopLeftBevel = value;
}

//  reads the data member bool
//      QQuickRectangleShapePrivate::explicitTopRightBevel
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickRectangleShapePrivate21explicitTopRightBevel(
    QQuickRectangleShapePrivate *self) {
  return self->explicitTopRightBevel;
}

//  writes the data member bool
//      QQuickRectangleShapePrivate::explicitTopRightBevel
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate21explicitTopRightBevel(
    QQuickRectangleShapePrivate *self,
    bool value) {
  self->explicitTopRightBevel = value;
}

//  reads the data member bool
//      QQuickRectangleShapePrivate::explicitBottomLeftBevel
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickRectangleShapePrivate23explicitBottomLeftBevel(
    QQuickRectangleShapePrivate *self) {
  return self->explicitBottomLeftBevel;
}

//  writes the data member bool
//      QQuickRectangleShapePrivate::explicitBottomLeftBevel
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate23explicitBottomLeftBevel(
    QQuickRectangleShapePrivate *self,
    bool value) {
  self->explicitBottomLeftBevel = value;
}

//  reads the data member bool
//      QQuickRectangleShapePrivate::explicitBottomRightBevel
extern "C" Q_DECL_EXPORT
bool ritual_get_27QQuickRectangleShapePrivate24explicitBottomRightBevel(
    QQuickRectangleShapePrivate *self) {
  return self->explicitBottomRightBevel;
}

//  writes the data member bool
//      QQuickRectangleShapePrivate::explicitBottomRightBevel
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate24explicitBottomRightBevel(
    QQuickRectangleShapePrivate *self,
    bool value) {
  self->explicitBottomRightBevel = value;
}

//  reads the data member qreal QQuickRectangleShapePrivate::borderOffset
extern "C" Q_DECL_EXPORT
qreal ritual_get_27QQuickRectangleShapePrivate12borderOffset(
    QQuickRectangleShapePrivate *self) {
  return self->borderOffset;
}

//  writes the data member qreal QQuickRectangleShapePrivate::borderOffset
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate12borderOffset(
    QQuickRectangleShapePrivate *self,
    qreal value) {
  self->borderOffset = value;
}

//  reads the data member qreal
//      QQuickRectangleShapePrivate::borderRadiusAdjustment
extern "C" Q_DECL_EXPORT
qreal ritual_get_27QQuickRectangleShapePrivate22borderRadiusAdjustment(
    QQuickRectangleShapePrivate *self) {
  return self->borderRadiusAdjustment;
}

//  writes the data member qreal
//      QQuickRectangleShapePrivate::borderRadiusAdjustment
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate22borderRadiusAdjustment(
    QQuickRectangleShapePrivate *self,
    qreal value) {
  self->borderRadiusAdjustment = value;
}

//  reads the data member Edge QQuickRectangleShapePrivate::firstVisibleEdge
extern "C" Q_DECL_EXPORT
QQuickRectangleShapePrivate::Edge ritual_get_27QQuickRectangleShapePrivate16firstVisibleEdge(
    QQuickRectangleShapePrivate *self) {
  return self->firstVisibleEdge;
}

//  writes the data member Edge QQuickRectangleShapePrivate::firstVisibleEdge
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate16firstVisibleEdge(
    QQuickRectangleShapePrivate *self,
    QQuickRectangleShapePrivate::Edge value) {
  self->firstVisibleEdge = value;
}

//  reads the data member QQuickRectangleShape::BorderMode
//      QQuickRectangleShapePrivate::borderMode
extern "C" Q_DECL_EXPORT
QQuickRectangleShape::BorderMode ritual_get_27QQuickRectangleShapePrivate10borderMode(
    QQuickRectangleShapePrivate *self) {
  return self->borderMode;
}

//  writes the data member QQuickRectangleShape::BorderMode
//      QQuickRectangleShapePrivate::borderMode
extern "C" Q_DECL_EXPORT
void ritual_set_27QQuickRectangleShapePrivate10borderMode(
    QQuickRectangleShapePrivate *self,
    QQuickRectangleShape::BorderMode value) {
  self->borderMode = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickRectangleShapePrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickRectangleShapePrivate() {
  return new QMetaType(QMetaType::fromType<QQuickRectangleShapePrivate>());
}
