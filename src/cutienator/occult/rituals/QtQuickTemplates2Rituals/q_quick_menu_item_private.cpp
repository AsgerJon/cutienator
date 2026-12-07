//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickmenuitem_p_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQmlModels/private/qtqmlmodelsglobal_p.h>
#include <QtGui/qtguiglobal.h>
#include <QtQuickTemplates2/qtquicktemplates2exports.h>
#include <QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#if QT_CONFIG(qml_object_model)
#include <QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#include <QtQuickTemplates2/QtQuickTemplates2>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qquickmenuitem_p.h>
#include <QtQuickTemplates2/private/qquickmenuitem_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpalette.h>
#include <QtCore/qpoint.h>
#include <QtGui/qeventpoint.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickitemchangelistener_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qquickmenuitem_p.h>
#include <QtQuickTemplates2/private/qquickmenuitem_p_p.h>
#include <QtQuickTemplates2/private/qquickmenu_p_p.h>
#include <QtQuickTemplates2/private/qquickdeferredexecute_p_p.h>
#include <QtGui/qpa/qplatformtheme.h>
#include <QtQuick/private/qquickevents_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quicktemplates/qquickmenuitem.cpp, line 143, as local:qquickmenuitem.cpp:arrowName
static inline QString arrowName() { return QStringLiteral("arrow"); }

//  from ../qtdeclarative/src/quicktemplates/qquickmenuitem.cpp, line 163, as _ZNK21QQuickMenuItemPrivate14acceptKeyClickEN2Qt3KeyE
inline bool QQuickMenuItemPrivate::acceptKeyClick(Qt::Key key) const
{
    return key == Qt::Key_Return || key == Qt::Key_Enter
            || QQuickAbstractButtonPrivate::acceptKeyClick(key);
}

//  from ../qtdeclarative/src/quicktemplates/qquickmenuitem.cpp, line 169, as _ZNK21QQuickMenuItemPrivate14defaultPaletteEv
inline QPalette QQuickMenuItemPrivate::defaultPalette() const
{
    return QQuickTheme::palette(QQuickTheme::Menu);
}

//  from ../qtdeclarative/src/quicktemplates/qquickmenuitem.cpp, line 99, as _ZN21QQuickMenuItemPrivate7setMenuEP10QQuickMenu
inline void QQuickMenuItemPrivate::setMenu(QQuickMenu *newMenu)
{
    Q_Q(QQuickMenuItem);
    if (menu == newMenu)
        return;

    menu = newMenu;
    emit q->menuChanged();
}

//  from ../qtdeclarative/src/quicktemplates/qquickmenuitem.cpp, line 109, as _ZN21QQuickMenuItemPrivate10setSubMenuEP10QQuickMenu
inline void QQuickMenuItemPrivate::setSubMenu(QQuickMenu *newSubMenu)
{
    Q_Q(QQuickMenuItem);
    if (subMenu == newSubMenu)
        return;

    if (subMenu) {
        QObject::disconnect(subMenu, &QQuickMenu::titleChanged, q, &QQuickAbstractButton::setText);
        QObject::disconnect(subMenu, &QQuickMenu::iconChanged, q, &QQuickAbstractButton::setIcon);
        QObjectPrivate::disconnect(subMenu, &QQuickPopup::enabledChanged, this, &QQuickMenuItemPrivate::updateEnabled);
    }

    if (newSubMenu) {
        QObject::connect(newSubMenu, &QQuickMenu::titleChanged, q, &QQuickAbstractButton::setText);
        QObject::connect(newSubMenu, &QQuickMenu::iconChanged, q, &QQuickAbstractButton::setIcon);
        QObjectPrivate::connect(newSubMenu, &QQuickPopup::enabledChanged, this, &QQuickMenuItemPrivate::updateEnabled);
        q->setText(newSubMenu->title());
        q->setIcon(newSubMenu->icon());
#if QT_CONFIG(wayland)
        QQuickMenuPrivate::get(newSubMenu)->extendedWindowType = QNativeInterface::Private::QWaylandWindow::SubMenu;
#endif
    }

    subMenu = newSubMenu;
    updateEnabled();
    emit q->subMenuChanged();
}

//  from ../qtdeclarative/src/quicktemplates/qquickmenuitem.cpp, line 137, as _ZN21QQuickMenuItemPrivate13updateEnabledEv
inline void QQuickMenuItemPrivate::updateEnabled()
{
    Q_Q(QQuickMenuItem);
    q->setEnabled(subMenu && subMenu->isEnabled());
}

//  from ../qtdeclarative/src/quicktemplates/qquickmenuitem.cpp, line 145, as _ZN21QQuickMenuItemPrivate11cancelArrowEv
inline void QQuickMenuItemPrivate::cancelArrow()
{
    Q_Q(QQuickAbstractButton);
    quickCancelDeferred(q, arrowName());
}

//  from ../qtdeclarative/src/quicktemplates/qquickmenuitem.cpp, line 151, as _ZN21QQuickMenuItemPrivate12executeArrowEb
inline void QQuickMenuItemPrivate::executeArrow(bool complete)
{
    Q_Q(QQuickMenuItem);
    if (arrow.wasExecuted())
        return;

    if (!arrow || complete)
        quickBeginDeferred(q, arrowName(), arrow);
    if (complete)
        quickCompleteDeferred(q, arrowName(), arrow);
}
//  -----------------------------------------------------------------------

//  A QQuickMenuItemPrivate that Python can take functions over in. Every QQuickMenuItemPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQQuickMenuItemPrivateCall0)(const void *, int, int *);
typedef const QPalette * (*CuteQQuickMenuItemPrivateCall1)(const void *, int *);
typedef bool (*CuteQQuickMenuItemPrivateCall2)(const void *, const QPointF *, ulong, int *);
typedef bool (*CuteQQuickMenuItemPrivateCall3)(const void *, const QPointF *, ulong, int *);
typedef bool (*CuteQQuickMenuItemPrivateCall4)(const void *, const QPointF *, ulong, int *);
typedef void (*CuteQQuickMenuItemPrivateCall5)(const void *, int *);
typedef void (*CuteQQuickMenuItemPrivateCall6)(const void *, int *);
typedef void (*CuteQQuickMenuItemPrivateCall7)(const void *, int *);
typedef void (*CuteQQuickMenuItemPrivateCall8)(const void *, QQuickItem *, int *);
typedef void (*CuteQQuickMenuItemPrivateCall9)(const void *, QQuickItem *, int *);
typedef void (*CuteQQuickMenuItemPrivateCall10)(const void *, QQuickItem *, int *);
#if QT_CONFIG(quicktemplates2_multitouch)
typedef bool (*CuteQQuickMenuItemPrivateCall11)(const void *, const QEventPoint *, int *);
#endif  // QT_CONFIG(quicktemplates2_multitouch)
typedef void (*CuteQQuickMenuItemPrivateCall12)(const void *, int *);
typedef void (*CuteQQuickMenuItemPrivateCall13)(const void *, int *);
typedef void (*CuteQQuickMenuItemPrivateCall14)(const void *, int *);
typedef void * (*CuteQQuickMenuItemPrivateCall15)(const void *, int *);
#if QT_CONFIG(accessibility)
typedef void (*CuteQQuickMenuItemPrivateCall16)(const void *, bool, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQQuickMenuItemPrivateCall17)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
typedef void (*CuteQQuickMenuItemPrivateCall18)(const void *, int *);
typedef void (*CuteQQuickMenuItemPrivateCall19)(const void *, int *);
typedef void (*CuteQQuickMenuItemPrivateCall20)(const void *, bool, int *);
typedef void (*CuteQQuickMenuItemPrivateCall21)(const void *, int *);
typedef void (*CuteQQuickMenuItemPrivateCall22)(const void *, bool, int *);
typedef void (*CuteQQuickMenuItemPrivateCall23)(const void *, QQuickItem *, const QQuickGeometryChange *, const QRectF *, int *);
typedef void (*CuteQQuickMenuItemPrivateCall24)(const void *, QQuickItem *, int, int *);
typedef bool (*CuteQQuickMenuItemPrivateCall25)(const void *, int, int *);
typedef qreal (*CuteQQuickMenuItemPrivateCall26)(const void *, int *);
typedef qreal (*CuteQQuickMenuItemPrivateCall27)(const void *, int *);
typedef void (*CuteQQuickMenuItemPrivateCall28)(const void *, QQuickPointerHandler *, int *);
typedef void (*CuteQQuickMenuItemPrivateCall29)(const void *, QQuickPointerHandler *, int *);
typedef void * (*CuteQQuickMenuItemPrivateCall30)(const void *, const QMetaObject *, int *);
typedef void (*CuteQQuickMenuItemPrivateCall31)(const void *, QQuickItem *, bool, int *);
typedef qreal (*CuteQQuickMenuItemPrivateCall32)(const void *, int *);
typedef qreal (*CuteQQuickMenuItemPrivateCall33)(const void *, int *);
typedef void (*CuteQQuickMenuItemPrivateCall34)(const void *, int *);
typedef void (*CuteQQuickMenuItemPrivateCall35)(const void *, int *);
typedef bool (*CuteQQuickMenuItemPrivateCall36)(const void *, QQuickItem *, int *);
typedef bool (*CuteQQuickMenuItemPrivateCall37)(const void *, QPointerEvent *, bool, int *);
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef bool (*CuteQQuickMenuItemPrivateCall38)(const void *, QContextMenuEvent *, int *);
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef void (*CuteQQuickMenuItemPrivateCall39)(const void *, bool, int *);
typedef void * (*CuteQQuickMenuItemPrivateCall40)(const void *, int *);
typedef void (*CuteQQuickMenuItemPrivateCall41)(const void *, int *);
typedef void (*CuteQQuickMenuItemPrivateCall42)(const void *, int, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickMenuItemPrivateCall43)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickMenuItemPrivate : public QQuickMenuItemPrivate {
public:
  using QQuickMenuItemPrivate::QQuickMenuItemPrivate;
  void *taken[44] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK27QQuickAbstractButtonPrivate14acceptKeyClickEN2Qt3KeyE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK20QQuickControlPrivate14defaultPaletteEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate11handlePressERK7QPointFm")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate10handleMoveERK7QPointFm")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate13handleReleaseERK7QPointFm")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate12handleUngrabEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QQuickAbstractButtonPrivate21accessiblePressActionEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN27QQuickAbstractButtonPrivate22accessibleToggleActionEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate24itemImplicitWidthChangedEP10QQuickItem")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate25itemImplicitHeightChangedEP10QQuickItem")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate13itemDestroyedEP10QQuickItem")) {
      taken[10] = call;
      return true;
    }
#if QT_CONFIG(quicktemplates2_multitouch)
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate11acceptTouchERK11QEventPoint")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(quicktemplates2_multitouch)
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate12mirrorChangeEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate16resizeBackgroundEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate13resizeContentEv")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate14getContentItemEv")) {
      taken[15] = call;
      return true;
    }
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN11QAccessible18ActivationObserver26accessibilityActiveChangedEb")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate14accessibleRoleEv")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate11resolveFontEv")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate17cancelContentItemEv")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate18executeContentItemEb")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate16cancelBackgroundEv")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate17executeBackgroundEb")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate19itemGeometryChangedEP10QQuickItem20QQuickGeometryChangeRK6QRectF")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate16itemFocusChangedEP10QQuickItemN2Qt11FocusReasonE")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate24setLastFocusChangeReasonEN2Qt11FocusReasonE")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK20QQuickControlPrivate15getContentWidthEv")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK20QQuickControlPrivate16getContentHeightEv")) {
      taken[27] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate17addPointerHandlerEP20QQuickPointerHandler")) {
      taken[28] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate20removePointerHandlerEP20QQuickPointerHandler")) {
      taken[29] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate33attachedPropertyPropagator_parentEPK11QMetaObject")) {
      taken[30] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate25registerAsContainmentMaskEP10QQuickItemb")) {
      taken[31] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate16getImplicitWidthEv")) {
      taken[32] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate17getImplicitHeightEv")) {
      taken[33] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate20implicitWidthChangedEv")) {
      taken[34] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate21implicitHeightChangedEv")) {
      taken[35] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate16transformChangedEP10QQuickItem")) {
      taken[36] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate18handlePointerEventEP13QPointerEventb")) {
      taken[37] = call;
      return true;
    }
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate22handleContextMenuEventEP17QContextMenuEvent")) {
      taken[38] = call;
      return true;
    }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate10setVisibleEb")) {
      taken[39] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate19createTransformNodeEv")) {
      taken[40] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate12updatePolishEv")) {
      taken[41] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate12dumpItemTreeEi")) {
      taken[42] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[43] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  bool QQuickMenuItemPrivate::acceptKeyClick(Qt::Key key) const
  bool acceptKeyClick(Qt::Key key) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall0 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall0>(taken[0]);
      bool given = call(this, static_cast<int>(key), &handled);
      if (handled) return given;
    }
    return QQuickMenuItemPrivate::acceptKeyClick(key);
  }

  //  QPalette QQuickMenuItemPrivate::defaultPalette() const
  QPalette defaultPalette() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall1 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall1>(taken[1]);
      const QPalette * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQuickMenuItemPrivate::defaultPalette();
  }

  //  bool QQuickAbstractButtonPrivate::handlePress(const QPointF &point,
  //      ulong timestamp)
  bool handlePress(const QPointF &point, ulong timestamp) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall2 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall2>(taken[2]);
      bool given = call(this, &point, timestamp, &handled);
      if (handled) return given;
    }
    return QQuickAbstractButtonPrivate::handlePress(point, timestamp);
  }

  //  bool QQuickAbstractButtonPrivate::handleMove(const QPointF &point,
  //      ulong timestamp)
  bool handleMove(const QPointF &point, ulong timestamp) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall3 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall3>(taken[3]);
      bool given = call(this, &point, timestamp, &handled);
      if (handled) return given;
    }
    return QQuickAbstractButtonPrivate::handleMove(point, timestamp);
  }

  //  bool QQuickAbstractButtonPrivate::handleRelease(const QPointF &point,
  //      ulong timestamp)
  bool handleRelease(const QPointF &point, ulong timestamp) override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall4 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall4>(taken[4]);
      bool given = call(this, &point, timestamp, &handled);
      if (handled) return given;
    }
    return QQuickAbstractButtonPrivate::handleRelease(point, timestamp);
  }

  //  void QQuickAbstractButtonPrivate::handleUngrab()
  void handleUngrab() override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall5 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall5>(taken[5]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickAbstractButtonPrivate::handleUngrab();
  }

  //  void QQuickAbstractButtonPrivate::accessiblePressAction()
  void accessiblePressAction() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall6 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall6>(taken[6]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickAbstractButtonPrivate::accessiblePressAction();
  }

  //  void QQuickAbstractButtonPrivate::accessibleToggleAction()
  void accessibleToggleAction() override {
    if (taken[7]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall7 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall7>(taken[7]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickAbstractButtonPrivate::accessibleToggleAction();
  }

  //  void QQuickAbstractButtonPrivate::itemImplicitWidthChanged(QQuickItem
  //      *item)
  void itemImplicitWidthChanged(QQuickItem *item) override {
    if (taken[8]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall8 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall8>(taken[8]);
      call(this, item, &handled);
      if (handled) return;
    }
    QQuickAbstractButtonPrivate::itemImplicitWidthChanged(item);
  }

  //  void
  //      QQuickAbstractButtonPrivate::itemImplicitHeightChanged(QQuickItem
  //      *item)
  void itemImplicitHeightChanged(QQuickItem *item) override {
    if (taken[9]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall9 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall9>(taken[9]);
      call(this, item, &handled);
      if (handled) return;
    }
    QQuickAbstractButtonPrivate::itemImplicitHeightChanged(item);
  }

  //  void QQuickAbstractButtonPrivate::itemDestroyed(QQuickItem *item)
  void itemDestroyed(QQuickItem *item) override {
    if (taken[10]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall10 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall10>(taken[10]);
      call(this, item, &handled);
      if (handled) return;
    }
    QQuickAbstractButtonPrivate::itemDestroyed(item);
  }

#if QT_CONFIG(quicktemplates2_multitouch)
  //  bool QQuickControlPrivate::acceptTouch(const QTouchEvent::TouchPoint
  //      &point)
  bool acceptTouch(const QTouchEvent::TouchPoint &point) override {
    if (taken[11]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall11 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall11>(taken[11]);
      bool given = call(this, &point, &handled);
      if (handled) return given;
    }
    return QQuickControlPrivate::acceptTouch(point);
  }
#endif  // QT_CONFIG(quicktemplates2_multitouch)

  //  void QQuickControlPrivate::mirrorChange()
  void mirrorChange() override {
    if (taken[12]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall12 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall12>(taken[12]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickControlPrivate::mirrorChange();
  }

  //  void QQuickControlPrivate::resizeBackground()
  void resizeBackground() override {
    if (taken[13]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall13 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall13>(taken[13]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickControlPrivate::resizeBackground();
  }

  //  void QQuickControlPrivate::resizeContent()
  void resizeContent() override {
    if (taken[14]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall14 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall14>(taken[14]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickControlPrivate::resizeContent();
  }

  //  QQuickItem *QQuickControlPrivate::getContentItem()
  QQuickItem *getContentItem() override {
    if (taken[15]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall15 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall15>(taken[15]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQuickItem *>(given);
    }
    return QQuickControlPrivate::getContentItem();
  }

#if QT_CONFIG(accessibility)
  //  void QQuickControlPrivate::accessibilityActiveChanged(bool active)
  void accessibilityActiveChanged(bool active) override {
    if (taken[16]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall16 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall16>(taken[16]);
      call(this, active, &handled);
      if (handled) return;
    }
    QQuickControlPrivate::accessibilityActiveChanged(active);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessible::Role QQuickControlPrivate::accessibleRole() const
  QAccessible::Role accessibleRole() const override {
    if (taken[17]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall17 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall17>(taken[17]);
      int given = call(this, &handled);
      if (handled) return static_cast<QAccessible::Role>(given);
    }
    return QQuickControlPrivate::accessibleRole();
  }
#endif  // QT_CONFIG(accessibility)

  //  void QQuickControlPrivate::resolveFont()
  void resolveFont() override {
    if (taken[18]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall18 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall18>(taken[18]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickControlPrivate::resolveFont();
  }

  //  void QQuickControlPrivate::cancelContentItem()
  void cancelContentItem() override {
    if (taken[19]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall19 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall19>(taken[19]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickControlPrivate::cancelContentItem();
  }

  //  void QQuickControlPrivate::executeContentItem(bool complete)
  void executeContentItem(bool complete) override {
    if (taken[20]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall20 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall20>(taken[20]);
      call(this, complete, &handled);
      if (handled) return;
    }
    QQuickControlPrivate::executeContentItem(complete);
  }

  //  void QQuickControlPrivate::cancelBackground()
  void cancelBackground() override {
    if (taken[21]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall21 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall21>(taken[21]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickControlPrivate::cancelBackground();
  }

  //  void QQuickControlPrivate::executeBackground(bool complete)
  void executeBackground(bool complete) override {
    if (taken[22]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall22 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall22>(taken[22]);
      call(this, complete, &handled);
      if (handled) return;
    }
    QQuickControlPrivate::executeBackground(complete);
  }

  //  void QQuickControlPrivate::itemGeometryChanged(QQuickItem *item,
  //      QQuickGeometryChange change, const QRectF &diff)
  void itemGeometryChanged(
      QQuickItem *item,
      QQuickGeometryChange change,
      const QRectF &diff) override {
    if (taken[23]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall23 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall23>(taken[23]);
      call(this, item, &change, &diff, &handled);
      if (handled) return;
    }
    QQuickControlPrivate::itemGeometryChanged(item, change, diff);
  }

  //  void QQuickControlPrivate::itemFocusChanged(QQuickItem *item,
  //      Qt::FocusReason reason)
  void itemFocusChanged(QQuickItem *item, Qt::FocusReason reason) override {
    if (taken[24]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall24 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall24>(taken[24]);
      call(this, item, static_cast<int>(reason), &handled);
      if (handled) return;
    }
    QQuickControlPrivate::itemFocusChanged(item, reason);
  }

  //  bool QQuickControlPrivate::setLastFocusChangeReason(Qt::FocusReason
  //      a0)
  bool setLastFocusChangeReason(Qt::FocusReason a0) override {
    if (taken[25]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall25 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall25>(taken[25]);
      bool given = call(this, static_cast<int>(a0), &handled);
      if (handled) return given;
    }
    return QQuickControlPrivate::setLastFocusChangeReason(a0);
  }

  //  qreal QQuickControlPrivate::getContentWidth() const
  qreal getContentWidth() const override {
    if (taken[26]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall26 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall26>(taken[26]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return QQuickControlPrivate::getContentWidth();
  }

  //  qreal QQuickControlPrivate::getContentHeight() const
  qreal getContentHeight() const override {
    if (taken[27]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall27 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall27>(taken[27]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return QQuickControlPrivate::getContentHeight();
  }

  //  void QQuickItemPrivate::addPointerHandler(QQuickPointerHandler *h)
  void addPointerHandler(QQuickPointerHandler *h) override {
    if (taken[28]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall28 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall28>(taken[28]);
      call(this, h, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::addPointerHandler(h);
  }

  //  void QQuickItemPrivate::removePointerHandler(QQuickPointerHandler *h)
  void removePointerHandler(QQuickPointerHandler *h) override {
    if (taken[29]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall29 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall29>(taken[29]);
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
    if (taken[30]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall30 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall30>(taken[30]);
      void * given = call(this, attachedType, &handled);
      if (handled) return static_cast<QtPrivate::QQuickAttachedPropertyPropagator *>(given);
    }
    return QQuickItemPrivate::attachedPropertyPropagator_parent(attachedType);
  }

  //  void QQuickItemPrivate::registerAsContainmentMask(QQuickItem *a0,
  //      bool a1)
  void registerAsContainmentMask(QQuickItem *a0, bool a1) override {
    if (taken[31]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall31 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall31>(taken[31]);
      call(this, a0, a1, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::registerAsContainmentMask(a0, a1);
  }

  //  qreal QQuickItemPrivate::getImplicitWidth() const
  qreal getImplicitWidth() const override {
    if (taken[32]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall32 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall32>(taken[32]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::getImplicitWidth();
  }

  //  qreal QQuickItemPrivate::getImplicitHeight() const
  qreal getImplicitHeight() const override {
    if (taken[33]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall33 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall33>(taken[33]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::getImplicitHeight();
  }

  //  void QQuickItemPrivate::implicitWidthChanged()
  void implicitWidthChanged() override {
    if (taken[34]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall34 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall34>(taken[34]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::implicitWidthChanged();
  }

  //  void QQuickItemPrivate::implicitHeightChanged()
  void implicitHeightChanged() override {
    if (taken[35]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall35 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall35>(taken[35]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::implicitHeightChanged();
  }

  //  bool QQuickItemPrivate::transformChanged(QQuickItem *transformedItem)
  bool transformChanged(QQuickItem *transformedItem) override {
    if (taken[36]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall36 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall36>(taken[36]);
      bool given = call(this, transformedItem, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::transformChanged(transformedItem);
  }

  //  bool QQuickItemPrivate::handlePointerEvent(QPointerEvent *a0, bool
  //      avoidGrabbers)
  bool handlePointerEvent(QPointerEvent *a0, bool avoidGrabbers) override {
    if (taken[37]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall37 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall37>(taken[37]);
      bool given = call(this, a0, avoidGrabbers, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::handlePointerEvent(a0, avoidGrabbers);
  }

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
  //  bool QQuickItemPrivate::handleContextMenuEvent(QContextMenuEvent
  //      *event)
  bool handleContextMenuEvent(QContextMenuEvent *event) override {
    if (taken[38]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall38 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall38>(taken[38]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::handleContextMenuEvent(event);
  }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

  //  void QQuickItemPrivate::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[39]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall39 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall39>(taken[39]);
      call(this, visible, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::setVisible(visible);
  }

  //  QSGTransformNode *QQuickItemPrivate::createTransformNode()
  QSGTransformNode *createTransformNode() override {
    if (taken[40]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall40 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall40>(taken[40]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QSGTransformNode *>(given);
    }
    return QQuickItemPrivate::createTransformNode();
  }

  //  void QQuickItemPrivate::updatePolish()
  void updatePolish() override {
    if (taken[41]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall41 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall41>(taken[41]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::updatePolish();
  }

  //  void QQuickItemPrivate::dumpItemTree(int indent) const
  void dumpItemTree(int indent) const override {
    if (taken[42]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall42 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall42>(taken[42]);
      call(this, indent, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::dumpItemTree(indent);
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[43]) {
      int handled = 0;
      CuteQQuickMenuItemPrivateCall43 call = reinterpret_cast<CuteQQuickMenuItemPrivateCall43>(taken[43]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickMenuItem *QQuickMenuItemPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickMenuItem *ritual_ZN21QQuickMenuItemPrivate6q_funcEv(
    QQuickMenuItemPrivate *self) {
  return self->q_func();
}

//  const QQuickMenuItem *QQuickMenuItemPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickMenuItem *ritual_ZNK21QQuickMenuItemPrivate6q_funcEv(
    const QQuickMenuItemPrivate *self) {
  return self->q_func();
}

//  QQuickMenuItemPrivate *QQuickMenuItemPrivate::get(QQuickMenuItem *item)
extern "C" Q_DECL_EXPORT
QQuickMenuItemPrivate *ritual_ZN21QQuickMenuItemPrivate3getEP14QQuickMenuItem(
    QQuickMenuItem *item) {
  return QQuickMenuItemPrivate::get(item);
}

//  void QQuickMenuItemPrivate::setMenu(QQuickMenu *menu)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickMenuItemPrivate7setMenuEP10QQuickMenu(
    QQuickMenuItemPrivate *self,
    QQuickMenu *menu) {
  self->setMenu(menu);
}

//  void QQuickMenuItemPrivate::setSubMenu(QQuickMenu *subMenu)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickMenuItemPrivate10setSubMenuEP10QQuickMenu(
    QQuickMenuItemPrivate *self,
    QQuickMenu *subMenu) {
  self->setSubMenu(subMenu);
}

//  void QQuickMenuItemPrivate::updateEnabled()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickMenuItemPrivate13updateEnabledEv(
    QQuickMenuItemPrivate *self) {
  self->updateEnabled();
}

//  void QQuickMenuItemPrivate::cancelArrow()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickMenuItemPrivate11cancelArrowEv(
    QQuickMenuItemPrivate *self) {
  self->cancelArrow();
}

//  bool QQuickMenuItemPrivate::acceptKeyClick(Qt::Key key) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QQuickMenuItemPrivate14acceptKeyClickEN2Qt3KeyE(
    const QQuickMenuItemPrivate *self,
    Qt::Key key) {
  return self->acceptKeyClick(key);
}

//  QPalette QQuickMenuItemPrivate::defaultPalette() const
extern "C" Q_DECL_EXPORT
QPalette *ritual_ZNK21QQuickMenuItemPrivate14defaultPaletteEv(
    const QQuickMenuItemPrivate *self) {
  return new QPalette(self->defaultPalette());
}

//  a Python function taken by a CuteQQuickMenuItemPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickMenuItemPrivate(
    QQuickMenuItemPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickMenuItemPrivate *>(self)->take(key, call);
}

//  bool QQuickMenuItemPrivate::acceptKeyClick(Qt::Key key) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK21QQuickMenuItemPrivate14acceptKeyClickEN2Qt3KeyE(
    const QQuickMenuItemPrivate *self,
    Qt::Key key) {
  return self->QQuickMenuItemPrivate::acceptKeyClick(key);
}

//  QPalette QQuickMenuItemPrivate::defaultPalette() const
extern "C" Q_DECL_EXPORT
QPalette *ritual_own_ZNK21QQuickMenuItemPrivate14defaultPaletteEv(
    const QQuickMenuItemPrivate *self) {
  return new QPalette(self->QQuickMenuItemPrivate::defaultPalette());
}

#endif  // QT_CONFIG(qml_object_model)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(qml_object_model)

//  QQuickMenuItemPrivate::QQuickMenuItemPrivate()
extern "C" Q_DECL_EXPORT
QQuickMenuItemPrivate *ritual_ZN21QQuickMenuItemPrivateC1Ev() {
  return new CuteQQuickMenuItemPrivate();
}

//  reads the data member bool QQuickMenuItemPrivate::highlighted
extern "C" Q_DECL_EXPORT
bool ritual_get_21QQuickMenuItemPrivate11highlighted(
    QQuickMenuItemPrivate *self) {
  return self->highlighted;
}

//  writes the data member bool QQuickMenuItemPrivate::highlighted
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickMenuItemPrivate11highlighted(
    QQuickMenuItemPrivate *self,
    bool value) {
  self->highlighted = value;
}

//  reads the data member QQuickMenu * QQuickMenuItemPrivate::menu
extern "C" Q_DECL_EXPORT
QQuickMenu *ritual_get_21QQuickMenuItemPrivate4menu(
    QQuickMenuItemPrivate *self) {
  return self->menu;
}

//  writes the data member QQuickMenu * QQuickMenuItemPrivate::menu
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickMenuItemPrivate4menu(
    QQuickMenuItemPrivate *self,
    QQuickMenu *value) {
  self->menu = value;
}

//  reads the data member qreal QQuickMenuItemPrivate::implicitTextPadding
extern "C" Q_DECL_EXPORT
qreal ritual_get_21QQuickMenuItemPrivate19implicitTextPadding(
    QQuickMenuItemPrivate *self) {
  return self->implicitTextPadding;
}

//  writes the data member qreal QQuickMenuItemPrivate::implicitTextPadding
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickMenuItemPrivate19implicitTextPadding(
    QQuickMenuItemPrivate *self,
    qreal value) {
  self->implicitTextPadding = value;
}

#endif  // QT_CONFIG(qml_object_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(qml_object_model)

//  void QQuickMenuItemPrivate::executeArrow(bool complete)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QQuickMenuItemPrivate12executeArrowEb(
    QQuickMenuItemPrivate *self,
    bool complete) {
  self->executeArrow(complete);
}

#endif  // QT_CONFIG(qml_object_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(qml_object_model)

//  reads the data member QPointer<QQuickMenu> QQuickMenuItemPrivate::subMenu
extern "C" Q_DECL_EXPORT
QQuickMenu *ritual_get_21QQuickMenuItemPrivate7subMenu(
    QQuickMenuItemPrivate *self) {
  return (self->subMenu).data();
}

//  writes the data member QPointer<QQuickMenu>
//      QQuickMenuItemPrivate::subMenu
extern "C" Q_DECL_EXPORT
void ritual_set_21QQuickMenuItemPrivate7subMenu(
    QQuickMenuItemPrivate *self,
    QQuickMenu *value) {
  self->subMenu = QPointer<QQuickMenu>(value);
}

#endif  // QT_CONFIG(qml_object_model)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(qml_object_model)

//  the QMetaType of QQuickMenuItemPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickMenuItemPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickMenuItemPrivate>());
}

#endif  // QT_CONFIG(qml_object_model)
