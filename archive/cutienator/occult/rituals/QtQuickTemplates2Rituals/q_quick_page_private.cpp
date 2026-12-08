//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickpage_p_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#include <QtQuickTemplates2/QtQuickTemplates2>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qquickpage_p.h>
#include <QtQuickTemplates2/private/qquickpage_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickitemchangelistener_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#include <QtGui/qeventpoint.h>
#include <QtGui/qpalette.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qquickpage_p.h>
#include <QtQuickTemplates2/private/qquickpage_p_p.h>
#include <QtQuickTemplates2/private/qquicktoolbar_p.h>
#if QT_CONFIG(quicktemplates2_container)
#include <QtQuickTemplates2/private/qquicktabbar_p.h>
#include <QtQuickTemplates2/private/qquickdialogbuttonbox_p.h>
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quicktemplates/qquickpage.cpp, line 106, as _ZN17QQuickPagePrivate8relayoutEv
inline void QQuickPagePrivate::relayout()
{
    Q_Q(QQuickPage);
    const qreal hh = header && header->isVisible() ? header->height() : 0;
    const qreal fh = footer && footer->isVisible() ? footer->height() : 0;
    const qreal hsp = hh > 0 ? spacing : 0;
    const qreal fsp = fh > 0 ? spacing : 0;

    if (contentItem) {
        contentItem->setY(q->topPadding() + hh + hsp);
        contentItem->setX(q->leftPadding());
        contentItem->setWidth(q->availableWidth());
        contentItem->setHeight(q->availableHeight() - hh - fh - hsp - fsp);
    }

    if (header) {
        header->setY(0);
        header->setWidth(q->width());
    }

    if (footer) {
        footer->setY(q->height() - footer->height());
        footer->setWidth(q->width());
    }
}

//  from ../qtdeclarative/src/quicktemplates/qquickpage.cpp, line 132, as _ZN17QQuickPagePrivate13resizeContentEv
inline void QQuickPagePrivate::resizeContent()
{
    relayout();
}

//  from ../qtdeclarative/src/quicktemplates/qquickpage.cpp, line 137, as _ZN17QQuickPagePrivate21itemVisibilityChangedEP10QQuickItem
inline void QQuickPagePrivate::itemVisibilityChanged(QQuickItem *item)
{
    Q_Q(QQuickPage);
    QQuickPanePrivate::itemVisibilityChanged(item);
    QScopedValueRollback signalGuard(emittingImplicitSizeChangedSignals, true);
    if (item == header) {
        emit q->implicitHeaderWidthChanged();
        emit q->implicitHeaderHeightChanged();
        relayout();
    } else if (item == footer) {
        emit q->implicitFooterWidthChanged();
        emit q->implicitFooterHeightChanged();
        relayout();
    }
}

//  from ../qtdeclarative/src/quicktemplates/qquickpage.cpp, line 153, as _ZN17QQuickPagePrivate24itemImplicitWidthChangedEP10QQuickItem
inline void QQuickPagePrivate::itemImplicitWidthChanged(QQuickItem *item)
{
    Q_Q(QQuickPage);
    QQuickPanePrivate::itemImplicitWidthChanged(item);

    // Avoid binding loops by skipping signal emission if we're already doing it.
    if (emittingImplicitSizeChangedSignals)
        return;

    if (item == header)
        emit q->implicitHeaderWidthChanged();
    else if (item == footer)
        emit q->implicitFooterWidthChanged();
}

//  from ../qtdeclarative/src/quicktemplates/qquickpage.cpp, line 168, as _ZN17QQuickPagePrivate25itemImplicitHeightChangedEP10QQuickItem
inline void QQuickPagePrivate::itemImplicitHeightChanged(QQuickItem *item)
{
    Q_Q(QQuickPage);
    QQuickPanePrivate::itemImplicitHeightChanged(item);

    // Avoid binding loops by skipping signal emission if we're already doing it.
    if (emittingImplicitSizeChangedSignals)
        return;

    if (item == header)
        emit q->implicitHeaderHeightChanged();
    else if (item == footer)
        emit q->implicitFooterHeightChanged();
}

//  from ../qtdeclarative/src/quicktemplates/qquickpage.cpp, line 183, as _ZN17QQuickPagePrivate19itemGeometryChangedEP10QQuickItem20QQuickGeometryChangeRK6QRectF
inline void QQuickPagePrivate::itemGeometryChanged(QQuickItem *item, QQuickGeometryChange change, const QRectF & diff)
{
    QQuickPanePrivate::itemGeometryChanged(item, change, diff);
    if (item == header || item == footer)
        relayout();
}

//  from ../qtdeclarative/src/quicktemplates/qquickpage.cpp, line 190, as _ZN17QQuickPagePrivate13itemDestroyedEP10QQuickItem
inline void QQuickPagePrivate::itemDestroyed(QQuickItem *item)
{
    Q_Q(QQuickPage);
    QQuickPanePrivate::itemDestroyed(item);
    if (item == header) {
        header = nullptr;
        relayout();
        emit q->implicitHeaderWidthChanged();
        emit q->implicitHeaderHeightChanged();
        emit q->headerChanged();
    } else if (item == footer) {
        footer = nullptr;
        relayout();
        emit q->implicitFooterWidthChanged();
        emit q->implicitFooterHeightChanged();
        emit q->footerChanged();
    }
}
//  -----------------------------------------------------------------------

//  A QQuickPagePrivate that Python can take functions over in. Every QQuickPagePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickPagePrivateCall0)(const void *, int *);
typedef void (*CuteQQuickPagePrivateCall1)(const void *, QQuickItem *, int *);
typedef void (*CuteQQuickPagePrivateCall2)(const void *, QQuickItem *, int *);
typedef void (*CuteQQuickPagePrivateCall3)(const void *, QQuickItem *, int *);
typedef void (*CuteQQuickPagePrivateCall4)(const void *, QQuickItem *, const QQuickGeometryChange *, const QRectF *, int *);
typedef void (*CuteQQuickPagePrivateCall5)(const void *, QQuickItem *, int *);
typedef const QList<QQuickItem *> * (*CuteQQuickPagePrivateCall6)(const void *, int *);
typedef void * (*CuteQQuickPagePrivateCall7)(const void *, int *);
typedef void * (*CuteQQuickPagePrivateCall8)(const void *, int *);
typedef qreal (*CuteQQuickPagePrivateCall9)(const void *, int *);
typedef qreal (*CuteQQuickPagePrivateCall10)(const void *, int *);
typedef bool (*CuteQQuickPagePrivateCall11)(const void *, const QPointF *, ulong, int *);
#if QT_CONFIG(quicktemplates2_multitouch)
typedef bool (*CuteQQuickPagePrivateCall12)(const void *, const QEventPoint *, int *);
#endif  // QT_CONFIG(quicktemplates2_multitouch)
typedef bool (*CuteQQuickPagePrivateCall13)(const void *, const QPointF *, ulong, int *);
typedef bool (*CuteQQuickPagePrivateCall14)(const void *, const QPointF *, ulong, int *);
typedef void (*CuteQQuickPagePrivateCall15)(const void *, int *);
typedef void (*CuteQQuickPagePrivateCall16)(const void *, int *);
typedef void (*CuteQQuickPagePrivateCall17)(const void *, int *);
#if QT_CONFIG(accessibility)
typedef void (*CuteQQuickPagePrivateCall18)(const void *, bool, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQQuickPagePrivateCall19)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
typedef void (*CuteQQuickPagePrivateCall20)(const void *, int *);
typedef void (*CuteQQuickPagePrivateCall21)(const void *, int *);
typedef void (*CuteQQuickPagePrivateCall22)(const void *, bool, int *);
typedef void (*CuteQQuickPagePrivateCall23)(const void *, int *);
typedef void (*CuteQQuickPagePrivateCall24)(const void *, bool, int *);
typedef void (*CuteQQuickPagePrivateCall25)(const void *, QQuickItem *, int, int *);
typedef bool (*CuteQQuickPagePrivateCall26)(const void *, int, int *);
typedef const QPalette * (*CuteQQuickPagePrivateCall27)(const void *, int *);
typedef void (*CuteQQuickPagePrivateCall28)(const void *, QQuickPointerHandler *, int *);
typedef void (*CuteQQuickPagePrivateCall29)(const void *, QQuickPointerHandler *, int *);
typedef void * (*CuteQQuickPagePrivateCall30)(const void *, const QMetaObject *, int *);
typedef void (*CuteQQuickPagePrivateCall31)(const void *, QQuickItem *, bool, int *);
typedef qreal (*CuteQQuickPagePrivateCall32)(const void *, int *);
typedef qreal (*CuteQQuickPagePrivateCall33)(const void *, int *);
typedef void (*CuteQQuickPagePrivateCall34)(const void *, int *);
typedef void (*CuteQQuickPagePrivateCall35)(const void *, int *);
typedef bool (*CuteQQuickPagePrivateCall36)(const void *, QQuickItem *, int *);
typedef bool (*CuteQQuickPagePrivateCall37)(const void *, QPointerEvent *, bool, int *);
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef bool (*CuteQQuickPagePrivateCall38)(const void *, QContextMenuEvent *, int *);
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef void (*CuteQQuickPagePrivateCall39)(const void *, bool, int *);
typedef void * (*CuteQQuickPagePrivateCall40)(const void *, int *);
typedef void (*CuteQQuickPagePrivateCall41)(const void *, int *);
typedef void (*CuteQQuickPagePrivateCall42)(const void *, int, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickPagePrivateCall43)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickPagePrivate : public QQuickPagePrivate {
public:
  using QQuickPagePrivate::QQuickPagePrivate;
  void *taken[44] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate13resizeContentEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickPagePrivate21itemVisibilityChangedEP10QQuickItem")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate24itemImplicitWidthChangedEP10QQuickItem")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate25itemImplicitHeightChangedEP10QQuickItem")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate19itemGeometryChangedEP10QQuickItem20QQuickGeometryChangeRK6QRectF")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate13itemDestroyedEP10QQuickItem")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QQuickPanePrivate17contentChildItemsEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QQuickPanePrivate13getFirstChildEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate14getContentItemEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK20QQuickControlPrivate15getContentWidthEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK20QQuickControlPrivate16getContentHeightEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate11handlePressERK7QPointFm")) {
      taken[11] = call;
      return true;
    }
#if QT_CONFIG(quicktemplates2_multitouch)
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate11acceptTouchERK11QEventPoint")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(quicktemplates2_multitouch)
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate10handleMoveERK7QPointFm")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate13handleReleaseERK7QPointFm")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate12handleUngrabEv")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate12mirrorChangeEv")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate16resizeBackgroundEv")) {
      taken[17] = call;
      return true;
    }
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN11QAccessible18ActivationObserver26accessibilityActiveChangedEb")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate14accessibleRoleEv")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate11resolveFontEv")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate17cancelContentItemEv")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate18executeContentItemEb")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate16cancelBackgroundEv")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate17executeBackgroundEb")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20QQuickControlPrivate16itemFocusChangedEP10QQuickItemN2Qt11FocusReasonE")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate24setLastFocusChangeReasonEN2Qt11FocusReasonE")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK20QQuickControlPrivate14defaultPaletteEv")) {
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

  //  void QQuickPagePrivate::resizeContent()
  void resizeContent() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall0 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickPagePrivate::resizeContent();
  }

  //  void QQuickPagePrivate::itemVisibilityChanged(QQuickItem *item)
  void itemVisibilityChanged(QQuickItem *item) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall1 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall1>(taken[1]);
      cuteCall(this, item, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickPagePrivate::itemVisibilityChanged(item);
  }

  //  void QQuickPagePrivate::itemImplicitWidthChanged(QQuickItem *item)
  void itemImplicitWidthChanged(QQuickItem *item) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall2 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall2>(taken[2]);
      cuteCall(this, item, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickPagePrivate::itemImplicitWidthChanged(item);
  }

  //  void QQuickPagePrivate::itemImplicitHeightChanged(QQuickItem *item)
  void itemImplicitHeightChanged(QQuickItem *item) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall3 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall3>(taken[3]);
      cuteCall(this, item, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickPagePrivate::itemImplicitHeightChanged(item);
  }

  //  void QQuickPagePrivate::itemGeometryChanged(QQuickItem *item,
  //      QQuickGeometryChange change, const QRectF &diff)
  void itemGeometryChanged(
      QQuickItem *item,
      QQuickGeometryChange change,
      const QRectF &diff) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall4 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall4>(taken[4]);
      cuteCall(this, item, &change, &diff, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickPagePrivate::itemGeometryChanged(item, change, diff);
  }

  //  void QQuickPagePrivate::itemDestroyed(QQuickItem *item)
  void itemDestroyed(QQuickItem *item) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall5 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall5>(taken[5]);
      cuteCall(this, item, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickPagePrivate::itemDestroyed(item);
  }

  //  QList<QQuickItem *> QQuickPanePrivate::contentChildItems() const
  QList<QQuickItem *> contentChildItems() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall6 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall6>(taken[6]);
      const QList<QQuickItem *> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQuickPanePrivate::contentChildItems();
  }

  //  QQuickItem *QQuickPanePrivate::getFirstChild() const
  QQuickItem *getFirstChild() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall7 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall7>(taken[7]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QQuickItem *>(cuteGiven);
    }
    return QQuickPanePrivate::getFirstChild();
  }

  //  QQuickItem *QQuickPanePrivate::getContentItem()
  QQuickItem *getContentItem() override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall8 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall8>(taken[8]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QQuickItem *>(cuteGiven);
    }
    return QQuickPanePrivate::getContentItem();
  }

  //  qreal QQuickPanePrivate::getContentWidth() const
  qreal getContentWidth() const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall9 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall9>(taken[9]);
      qreal cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickPanePrivate::getContentWidth();
  }

  //  qreal QQuickPanePrivate::getContentHeight() const
  qreal getContentHeight() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall10 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall10>(taken[10]);
      qreal cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickPanePrivate::getContentHeight();
  }

  //  bool QQuickPanePrivate::handlePress(const QPointF &point, ulong
  //      timestamp)
  bool handlePress(const QPointF &point, ulong timestamp) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall11 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall11>(taken[11]);
      bool cuteGiven = cuteCall(this, &point, timestamp, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickPanePrivate::handlePress(point, timestamp);
  }

#if QT_CONFIG(quicktemplates2_multitouch)
  //  bool QQuickControlPrivate::acceptTouch(const QTouchEvent::TouchPoint
  //      &point)
  bool acceptTouch(const QTouchEvent::TouchPoint &point) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall12 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, &point, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickControlPrivate::acceptTouch(point);
  }
#endif  // QT_CONFIG(quicktemplates2_multitouch)

  //  bool QQuickControlPrivate::handleMove(const QPointF &point, ulong
  //      timestamp)
  bool handleMove(const QPointF &point, ulong timestamp) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall13 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, &point, timestamp, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickControlPrivate::handleMove(point, timestamp);
  }

  //  bool QQuickControlPrivate::handleRelease(const QPointF &point, ulong
  //      timestamp)
  bool handleRelease(const QPointF &point, ulong timestamp) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall14 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall14>(taken[14]);
      bool cuteGiven = cuteCall(this, &point, timestamp, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickControlPrivate::handleRelease(point, timestamp);
  }

  //  void QQuickControlPrivate::handleUngrab()
  void handleUngrab() override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall15 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall15>(taken[15]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickControlPrivate::handleUngrab();
  }

  //  void QQuickControlPrivate::mirrorChange()
  void mirrorChange() override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall16 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall16>(taken[16]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickControlPrivate::mirrorChange();
  }

  //  void QQuickControlPrivate::resizeBackground()
  void resizeBackground() override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall17 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall17>(taken[17]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickControlPrivate::resizeBackground();
  }

#if QT_CONFIG(accessibility)
  //  void QQuickControlPrivate::accessibilityActiveChanged(bool active)
  void accessibilityActiveChanged(bool active) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall18 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall18>(taken[18]);
      cuteCall(this, active, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickControlPrivate::accessibilityActiveChanged(active);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QAccessible::Role QQuickControlPrivate::accessibleRole() const
  QAccessible::Role accessibleRole() const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall19 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall19>(taken[19]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessible::Role>(cuteGiven);
    }
    return QQuickControlPrivate::accessibleRole();
  }
#endif  // QT_CONFIG(accessibility)

  //  void QQuickControlPrivate::resolveFont()
  void resolveFont() override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall20 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall20>(taken[20]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickControlPrivate::resolveFont();
  }

  //  void QQuickControlPrivate::cancelContentItem()
  void cancelContentItem() override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall21 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall21>(taken[21]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickControlPrivate::cancelContentItem();
  }

  //  void QQuickControlPrivate::executeContentItem(bool complete)
  void executeContentItem(bool complete) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall22 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall22>(taken[22]);
      cuteCall(this, complete, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickControlPrivate::executeContentItem(complete);
  }

  //  void QQuickControlPrivate::cancelBackground()
  void cancelBackground() override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall23 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall23>(taken[23]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickControlPrivate::cancelBackground();
  }

  //  void QQuickControlPrivate::executeBackground(bool complete)
  void executeBackground(bool complete) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall24 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall24>(taken[24]);
      cuteCall(this, complete, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickControlPrivate::executeBackground(complete);
  }

  //  void QQuickControlPrivate::itemFocusChanged(QQuickItem *item,
  //      Qt::FocusReason reason)
  void itemFocusChanged(QQuickItem *item, Qt::FocusReason reason) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall25 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall25>(taken[25]);
      cuteCall(this, item, static_cast<int>(reason), &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickControlPrivate::itemFocusChanged(item, reason);
  }

  //  bool QQuickControlPrivate::setLastFocusChangeReason(Qt::FocusReason
  //      a0)
  bool setLastFocusChangeReason(Qt::FocusReason a0) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall26 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall26>(taken[26]);
      bool cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickControlPrivate::setLastFocusChangeReason(a0);
  }

  //  QPalette QQuickControlPrivate::defaultPalette() const
  QPalette defaultPalette() const override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall27 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall27>(taken[27]);
      const QPalette * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQuickControlPrivate::defaultPalette();
  }

  //  void QQuickItemPrivate::addPointerHandler(QQuickPointerHandler *h)
  void addPointerHandler(QQuickPointerHandler *h) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall28 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall28>(taken[28]);
      cuteCall(this, h, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItemPrivate::addPointerHandler(h);
  }

  //  void QQuickItemPrivate::removePointerHandler(QQuickPointerHandler *h)
  void removePointerHandler(QQuickPointerHandler *h) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall29 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall29>(taken[29]);
      cuteCall(this, h, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItemPrivate::removePointerHandler(h);
  }

  //  QtPrivate::QQuickAttachedPropertyPropagator
  //      *QQuickItemPrivate::attachedPropertyPropagator_parent(const
  //      QMetaObject *attachedType)
  QtPrivate::QQuickAttachedPropertyPropagator *attachedPropertyPropagator_parent(
      const QMetaObject *attachedType) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall30 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall30>(taken[30]);
      void * cuteGiven = cuteCall(this, attachedType, &cuteHandled);
      if (cuteHandled) return static_cast<QtPrivate::QQuickAttachedPropertyPropagator *>(cuteGiven);
    }
    return QQuickItemPrivate::attachedPropertyPropagator_parent(attachedType);
  }

  //  void QQuickItemPrivate::registerAsContainmentMask(QQuickItem *a0,
  //      bool a1)
  void registerAsContainmentMask(QQuickItem *a0, bool a1) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall31 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall31>(taken[31]);
      cuteCall(this, a0, a1, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItemPrivate::registerAsContainmentMask(a0, a1);
  }

  //  qreal QQuickItemPrivate::getImplicitWidth() const
  qreal getImplicitWidth() const override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall32 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall32>(taken[32]);
      qreal cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickItemPrivate::getImplicitWidth();
  }

  //  qreal QQuickItemPrivate::getImplicitHeight() const
  qreal getImplicitHeight() const override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall33 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall33>(taken[33]);
      qreal cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickItemPrivate::getImplicitHeight();
  }

  //  void QQuickItemPrivate::implicitWidthChanged()
  void implicitWidthChanged() override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall34 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall34>(taken[34]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItemPrivate::implicitWidthChanged();
  }

  //  void QQuickItemPrivate::implicitHeightChanged()
  void implicitHeightChanged() override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall35 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall35>(taken[35]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItemPrivate::implicitHeightChanged();
  }

  //  bool QQuickItemPrivate::transformChanged(QQuickItem *transformedItem)
  bool transformChanged(QQuickItem *transformedItem) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall36 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall36>(taken[36]);
      bool cuteGiven = cuteCall(this, transformedItem, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickItemPrivate::transformChanged(transformedItem);
  }

  //  bool QQuickItemPrivate::handlePointerEvent(QPointerEvent *a0, bool
  //      avoidGrabbers)
  bool handlePointerEvent(QPointerEvent *a0, bool avoidGrabbers) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall37 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall37>(taken[37]);
      bool cuteGiven = cuteCall(this, a0, avoidGrabbers, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickItemPrivate::handlePointerEvent(a0, avoidGrabbers);
  }

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
  //  bool QQuickItemPrivate::handleContextMenuEvent(QContextMenuEvent
  //      *event)
  bool handleContextMenuEvent(QContextMenuEvent *event) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall38 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall38>(taken[38]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickItemPrivate::handleContextMenuEvent(event);
  }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

  //  void QQuickItemPrivate::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall39 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall39>(taken[39]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItemPrivate::setVisible(visible);
  }

  //  QSGTransformNode *QQuickItemPrivate::createTransformNode()
  QSGTransformNode *createTransformNode() override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall40 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall40>(taken[40]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QSGTransformNode *>(cuteGiven);
    }
    return QQuickItemPrivate::createTransformNode();
  }

  //  void QQuickItemPrivate::updatePolish()
  void updatePolish() override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall41 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall41>(taken[41]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItemPrivate::updatePolish();
  }

  //  void QQuickItemPrivate::dumpItemTree(int indent) const
  void dumpItemTree(int indent) const override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall42 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall42>(taken[42]);
      cuteCall(this, indent, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItemPrivate::dumpItemTree(indent);
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQQuickPagePrivateCall43 cuteCall = reinterpret_cast<CuteQQuickPagePrivateCall43>(taken[43]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickPage *QQuickPagePrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickPage *ritual_ZN17QQuickPagePrivate6q_funcEv(QQuickPagePrivate *self) {
  return self->q_func();
}

//  const QQuickPage *QQuickPagePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickPage *ritual_ZNK17QQuickPagePrivate6q_funcEv(
    const QQuickPagePrivate *self) {
  return self->q_func();
}

//  void QQuickPagePrivate::relayout()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickPagePrivate8relayoutEv(QQuickPagePrivate *self) {
  self->relayout();
}

//  void QQuickPagePrivate::resizeContent()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickPagePrivate13resizeContentEv(QQuickPagePrivate *self) {
  self->resizeContent();
}

//  void QQuickPagePrivate::itemVisibilityChanged(QQuickItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickPagePrivate21itemVisibilityChangedEP10QQuickItem(
    QQuickPagePrivate *self,
    QQuickItem *item) {
  self->itemVisibilityChanged(item);
}

//  void QQuickPagePrivate::itemImplicitWidthChanged(QQuickItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickPagePrivate24itemImplicitWidthChangedEP10QQuickItem(
    QQuickPagePrivate *self,
    QQuickItem *item) {
  self->itemImplicitWidthChanged(item);
}

//  void QQuickPagePrivate::itemImplicitHeightChanged(QQuickItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickPagePrivate25itemImplicitHeightChangedEP10QQuickItem(
    QQuickPagePrivate *self,
    QQuickItem *item) {
  self->itemImplicitHeightChanged(item);
}

//  void QQuickPagePrivate::itemGeometryChanged(QQuickItem *item,
//      QQuickGeometryChange change, const QRectF &diff)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickPagePrivate19itemGeometryChangedEP10QQuickItem20QQuickGeometryChangeRK6QRectF(
    QQuickPagePrivate *self,
    QQuickItem *item,
    const QQuickGeometryChange *change,
    const QRectF *diff) {
  self->itemGeometryChanged(item, *change, *diff);
}

//  void QQuickPagePrivate::itemDestroyed(QQuickItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN17QQuickPagePrivate13itemDestroyedEP10QQuickItem(
    QQuickPagePrivate *self,
    QQuickItem *item) {
  self->itemDestroyed(item);
}

//  a Python function taken by a CuteQQuickPagePrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickPagePrivate(
    QQuickPagePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickPagePrivate *>(self)->take(key, call);
}

//  void QQuickPagePrivate::resizeContent()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QQuickPagePrivate13resizeContentEv(
    QQuickPagePrivate *self) {
  self->QQuickPagePrivate::resizeContent();
}

//  void QQuickPagePrivate::itemVisibilityChanged(QQuickItem *item)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QQuickPagePrivate21itemVisibilityChangedEP10QQuickItem(
    QQuickPagePrivate *self,
    QQuickItem *item) {
  self->QQuickPagePrivate::itemVisibilityChanged(item);
}

//  void QQuickPagePrivate::itemImplicitWidthChanged(QQuickItem *item)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QQuickPagePrivate24itemImplicitWidthChangedEP10QQuickItem(
    QQuickPagePrivate *self,
    QQuickItem *item) {
  self->QQuickPagePrivate::itemImplicitWidthChanged(item);
}

//  void QQuickPagePrivate::itemImplicitHeightChanged(QQuickItem *item)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QQuickPagePrivate25itemImplicitHeightChangedEP10QQuickItem(
    QQuickPagePrivate *self,
    QQuickItem *item) {
  self->QQuickPagePrivate::itemImplicitHeightChanged(item);
}

//  void QQuickPagePrivate::itemGeometryChanged(QQuickItem *item,
//      QQuickGeometryChange change, const QRectF &diff)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QQuickPagePrivate19itemGeometryChangedEP10QQuickItem20QQuickGeometryChangeRK6QRectF(
    QQuickPagePrivate *self,
    QQuickItem *item,
    const QQuickGeometryChange *change,
    const QRectF *diff) {
  self->QQuickPagePrivate::itemGeometryChanged(item, *change, *diff);
}

//  void QQuickPagePrivate::itemDestroyed(QQuickItem *item)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN17QQuickPagePrivate13itemDestroyedEP10QQuickItem(
    QQuickPagePrivate *self,
    QQuickItem *item) {
  self->QQuickPagePrivate::itemDestroyed(item);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  QQuickPagePrivate::QQuickPagePrivate()
extern "C" Q_DECL_EXPORT
QQuickPagePrivate *ritual_ZN17QQuickPagePrivateC1Ev() {
  return new CuteQQuickPagePrivate();
}

//  reads the data member QString QQuickPagePrivate::title
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QQuickPagePrivate5title(QQuickPagePrivate *self) {
  return new QString(self->title);
}

//  writes the data member QString QQuickPagePrivate::title
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickPagePrivate5title(
    QQuickPagePrivate *self,
    const QString *value) {
  self->title = *value;
}

//  reads the data member QQuickItem * QQuickPagePrivate::header
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_17QQuickPagePrivate6header(QQuickPagePrivate *self) {
  return self->header;
}

//  writes the data member QQuickItem * QQuickPagePrivate::header
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickPagePrivate6header(
    QQuickPagePrivate *self,
    QQuickItem *value) {
  self->header = value;
}

//  reads the data member QQuickItem * QQuickPagePrivate::footer
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_17QQuickPagePrivate6footer(QQuickPagePrivate *self) {
  return self->footer;
}

//  writes the data member QQuickItem * QQuickPagePrivate::footer
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickPagePrivate6footer(
    QQuickPagePrivate *self,
    QQuickItem *value) {
  self->footer = value;
}

//  reads the data member bool
//      QQuickPagePrivate::emittingImplicitSizeChangedSignals
extern "C" Q_DECL_EXPORT
bool ritual_get_17QQuickPagePrivate34emittingImplicitSizeChangedSignals(
    QQuickPagePrivate *self) {
  return self->emittingImplicitSizeChangedSignals;
}

//  writes the data member bool
//      QQuickPagePrivate::emittingImplicitSizeChangedSignals
extern "C" Q_DECL_EXPORT
void ritual_set_17QQuickPagePrivate34emittingImplicitSizeChangedSignals(
    QQuickPagePrivate *self,
    bool value) {
  self->emittingImplicitSizeChangedSignals = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQuickPagePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickPagePrivate() {
  return new QMetaType(QMetaType::fromType<QQuickPagePrivate>());
}
