//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qquicktableview_p_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtQuick/qtquickglobal.h>
#include <QtQuick/private/qtquickglobal_p.h>
#if QT_CONFIG(quick_tableview)
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquicktableview_p.h>
#include <QtQuick/private/qquicktableview_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>
#include <QtCore/qabstractitemmodel.h>
#include <QtCore/qsize.h>
#include <QtCore/qrect.h>
#include <QtCore/qtyperevision.h>
#include <QtCore/qvariant.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/private/qqmlchangeset_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qitemselectionmodel.h>
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickhandlerpoint_p.h>
#include <QtQuick/private/qquickitemchangelistener_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>
#include <cstring>
#include <functional>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquicktableview_p.h>
#include <QtQuick/private/qquicktableview_p_p.h>
#include <QtCore/qdir.h>
#include <QtCore/qmimedata.h>
#include <QtCore/qtimer.h>
#include <QtQml/private/qqmlincubator_p.h>
#include <QtQml/qqmlinfo.h>
#include <QtQmlModels/private/qqmlchangeset_p.h>
#include <QtQmlModels/private/qqmldelegatecomponent_p.h>
#include <QtQmlModels/private/qqmldelegatemodel_p.h>
#include <QtQmlModels/private/qqmldelegatemodel_p_p.h>
#include <QtQuick/qquickitemgrabresult.h>
#include <QtQuick/private/qquickflickable_p_p.h>
#include <QtQuick/private/qquickitemviewfxitem_p_p.h>
#include <QtQuick/private/qquicktaphandler_p.h>
#include <QtCore/qtyperevision.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quick/items/qquicktableview.cpp, line 3357, as _ZNK22QQuickTableViewPrivate14isColumnHiddenEi
inline bool QQuickTableViewPrivate::isColumnHidden(int column) const
{
    // A column is hidden if the width is explicit set to zero (either by
    // using a columnWidthProvider, or by overriding getColumnWidth()).
    return qFuzzyIsNull(getColumnWidth(column));
}

//  from ../qtdeclarative/src/quick/items/qquicktableview.cpp, line 3364, as _ZNK22QQuickTableViewPrivate11isRowHiddenEi
inline bool QQuickTableViewPrivate::isRowHidden(int row) const
{
    // A row is hidden if the height is explicit set to zero (either by
    // using a rowHeightProvider, or by overriding getRowHeight()).
    return qFuzzyIsNull(getRowHeight(row));
}

//  from ../qtdeclarative/src/quick/items/qquicktableview.cpp, line 2287, as _ZNK22QQuickTableViewPrivate16edgeToArrayIndexEN2Qt4EdgeE
inline int QQuickTableViewPrivate::edgeToArrayIndex(Qt::Edge edge) const
{
    return int(log2(float(edge)));
}

//  from ../qtdeclarative/src/quick/items/qquicktableview.cpp, line 4536, as _ZN22QQuickTableViewPrivate18syncRebuildOptionsEv
inline void QQuickTableViewPrivate::syncRebuildOptions()
{
    if (!scheduledRebuildOptions)
        return;

    rebuildState = RebuildState::Begin;
    rebuildOptions = scheduledRebuildOptions;
    scheduledRebuildOptions = RebuildOption::None;

    if (loadedItems.isEmpty())
        rebuildOptions.setFlag(RebuildOption::All);

    // Some options are exclusive:
    if (rebuildOptions.testFlag(RebuildOption::All)) {
        rebuildOptions.setFlag(RebuildOption::ViewportOnly, false);
        rebuildOptions.setFlag(RebuildOption::LayoutOnly, false);
        rebuildOptions.setFlag(RebuildOption::CalculateNewContentWidth);
        rebuildOptions.setFlag(RebuildOption::CalculateNewContentHeight);
    } else if (rebuildOptions.testFlag(RebuildOption::ViewportOnly)) {
        rebuildOptions.setFlag(RebuildOption::LayoutOnly, false);
    }

    if (rebuildOptions.testFlag(RebuildOption::PositionViewAtRow))
        rebuildOptions.setFlag(RebuildOption::CalculateNewTopLeftRow, false);

    if (rebuildOptions.testFlag(RebuildOption::PositionViewAtColumn))
        rebuildOptions.setFlag(RebuildOption::CalculateNewTopLeftColumn, false);
}

//  from ../qtdeclarative/src/quick/items/qquicktableview.cpp, line 1692, as _ZNK22QQuickTableViewPrivate19tableLayoutToStringEv
inline QString QQuickTableViewPrivate::tableLayoutToString() const
{
    if (loadedItems.isEmpty())
        return QLatin1String("table is empty!");
    return QString(QLatin1String("table cells: (%1,%2) -> (%3,%4), item count: %5, table rect: %6,%7 x %8,%9"))
            .arg(leftColumn()).arg(topRow())
            .arg(rightColumn()).arg(bottomRow())
            .arg(loadedItems.size())
            .arg(loadedTableOuterRect.x())
            .arg(loadedTableOuterRect.y())
            .arg(loadedTableOuterRect.width())
            .arg(loadedTableOuterRect.height());
}
//  -----------------------------------------------------------------------

//  A QQuickTableViewPrivate that Python can take functions over in. Every QQuickTableViewPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickTableViewPrivateCall0)(const void *, int *);
typedef void (*CuteQQuickTableViewPrivateCall1)(const void *, QQuickFlickablePrivate::AxisData *, qreal, qreal, int *);
typedef void (*CuteQQuickTableViewPrivateCall2)(const void *, int, QObject *, int *);
typedef void (*CuteQQuickTableViewPrivateCall3)(const void *, int, QObject *, int *);
typedef void (*CuteQQuickTableViewPrivateCall4)(const void *, int, QObject *, int *);
typedef void (*CuteQQuickTableViewPrivateCall5)(const void *, int, QObject *, int *);
typedef void (*CuteQQuickTableViewPrivateCall6)(const void *, const QQmlChangeSet *, bool, int *);
typedef void (*CuteQQuickTableViewPrivateCall7)(const void *, int, QObject *, bool, int *);
typedef void (*CuteQQuickTableViewPrivateCall8)(const void *, int *);
typedef void (*CuteQQuickTableViewPrivateCall9)(const void *, int *);
typedef void (*CuteQQuickTableViewPrivateCall10)(const void *, int *);
typedef const QVariant * (*CuteQQuickTableViewPrivateCall11)(const void *, int *);
typedef void (*CuteQQuickTableViewPrivateCall12)(const void *, const QVariant *, int *);
typedef void (*CuteQQuickTableViewPrivateCall13)(const void *, int *);
typedef void (*CuteQQuickTableViewPrivateCall14)(const void *, int *);
typedef void (*CuteQQuickTableViewPrivateCall15)(const void *, int *);
typedef void * (*CuteQQuickTableViewPrivateCall16)(const void *, int *);
typedef void * (*CuteQQuickTableViewPrivateCall17)(const void *, int *);
typedef bool (*CuteQQuickTableViewPrivateCall18)(const void *, int *);
typedef bool (*CuteQQuickTableViewPrivateCall19)(const void *, const QPointF *, int, int *);
typedef void (*CuteQQuickTableViewPrivateCall20)(const void *, const QPointF *, int *);
typedef void (*CuteQQuickTableViewPrivateCall21)(const void *, const QPointF *, int *);
typedef void (*CuteQQuickTableViewPrivateCall22)(const void *, int *);
typedef void (*CuteQQuickTableViewPrivateCall23)(const void *, int *);
typedef const QRectF * (*CuteQQuickTableViewPrivateCall24)(const void *, int *);
typedef const QSizeF * (*CuteQQuickTableViewPrivateCall25)(const void *, const QPointF *, const QSizeF *, int *);
typedef void (*CuteQQuickTableViewPrivateCall26)(const void *, const QRect *, const QRect *, int *);
typedef int (*CuteQQuickTableViewPrivateCall27)(const void *, int, int *);
typedef int (*CuteQQuickTableViewPrivateCall28)(const void *, int, int *);
typedef int (*CuteQQuickTableViewPrivateCall29)(const void *, int, int *);
typedef int (*CuteQQuickTableViewPrivateCall30)(const void *, int, int *);
typedef bool (*CuteQQuickTableViewPrivateCall31)(const void *, QQuickFlickablePrivate::AxisData *, qreal, qreal, qreal, void *, int, qreal, int *);
typedef void (*CuteQQuickTableViewPrivateCall32)(const void *, QQuickItem *, const QQuickGeometryChange *, const QRectF *, int *);
typedef void (*CuteQQuickTableViewPrivateCall33)(const void *, QQuickPointerHandler *, int *);
typedef bool (*CuteQQuickTableViewPrivateCall34)(const void *, const QPointerEvent *, int *);
typedef void (*CuteQQuickTableViewPrivateCall35)(const void *, QQuickPointerHandler *, int *);
typedef void * (*CuteQQuickTableViewPrivateCall36)(const void *, const QMetaObject *, int *);
typedef void (*CuteQQuickTableViewPrivateCall37)(const void *, QQuickItem *, bool, int *);
typedef bool (*CuteQQuickTableViewPrivateCall38)(const void *, int, int *);
typedef qreal (*CuteQQuickTableViewPrivateCall39)(const void *, int *);
typedef qreal (*CuteQQuickTableViewPrivateCall40)(const void *, int *);
typedef void (*CuteQQuickTableViewPrivateCall41)(const void *, int *);
typedef void (*CuteQQuickTableViewPrivateCall42)(const void *, int *);
#if QT_CONFIG(accessibility)
typedef int (*CuteQQuickTableViewPrivateCall43)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
typedef bool (*CuteQQuickTableViewPrivateCall44)(const void *, QQuickItem *, int *);
typedef bool (*CuteQQuickTableViewPrivateCall45)(const void *, QPointerEvent *, bool, int *);
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef bool (*CuteQQuickTableViewPrivateCall46)(const void *, QContextMenuEvent *, int *);
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef void (*CuteQQuickTableViewPrivateCall47)(const void *, bool, int *);
typedef void * (*CuteQQuickTableViewPrivateCall48)(const void *, int *);
typedef void (*CuteQQuickTableViewPrivateCall49)(const void *, int *);
typedef void (*CuteQQuickTableViewPrivateCall50)(const void *, int, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickTableViewPrivateCall51)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickTableViewPrivate : public QQuickTableViewPrivate {
public:
  using QQuickTableViewPrivate::QQuickTableViewPrivate;
  void *taken[52] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate12updatePolishEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickFlickablePrivate5fixupERNS_8AxisDataEdd")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickTableViewPrivate16initItemCallbackEiP7QObject")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickTableViewPrivate19itemCreatedCallbackEiP7QObject")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickTableViewPrivate18itemPooledCallbackEiP7QObject")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickTableViewPrivate18itemReusedCallbackEiP7QObject")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickTableViewPrivate12modelUpdatedERK13QQmlChangeSetb")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickTableViewPrivate20updateItemPropertiesEiP7QObjectb")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickTableViewPrivate22syncWithPendingChangesEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickTableViewPrivate12syncDelegateEv")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickTableViewPrivate23syncDelegateModelAccessEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK22QQuickTableViewPrivate9modelImplEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickTableViewPrivate12setModelImplERK8QVariant")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickTableViewPrivate9syncModelEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickTableViewPrivate12syncSyncViewEv")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickTableViewPrivate16syncPositionViewEv")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickTableViewPrivate20selectionSourceModelEv")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QQuickSelectable29selectionPointerHandlerTargetEv")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QQuickSelectable12hasSelectionEv")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickSelectable14startSelectionERK7QPointF6QFlagsIN2Qt16KeyboardModifierEE")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickSelectable20setSelectionStartPosERK7QPointF")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickSelectable18setSelectionEndPosERK7QPointF")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickSelectable14clearSelectionEv")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickSelectable18normalizeSelectionEv")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QQuickSelectable18selectionRectangleEv")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickSelectable18scrollTowardsPointERK7QPointFRK6QSizeF")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickTableViewPrivate15updateSelectionERK5QRectS2_")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK22QQuickTableViewPrivate15logicalRowIndexEi")) {
      taken[27] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK22QQuickTableViewPrivate18logicalColumnIndexEi")) {
      taken[28] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK22QQuickTableViewPrivate14visualRowIndexEi")) {
      taken[29] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK22QQuickTableViewPrivate17visualColumnIndexEi")) {
      taken[30] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickFlickablePrivate5flickERNS_8AxisDataEdddPFvPvEN6QEvent4TypeEd")) {
      taken[31] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickFlickablePrivate19itemGeometryChangedEP10QQuickItem20QQuickGeometryChangeRK6QRectF")) {
      taken[32] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate17addPointerHandlerEP20QQuickPointerHandler")) {
      taken[33] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickFlickablePrivate17wantsPointerEventEPK13QPointerEvent")) {
      taken[34] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate20removePointerHandlerEP20QQuickPointerHandler")) {
      taken[35] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate33attachedPropertyPropagator_parentEPK11QMetaObject")) {
      taken[36] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate25registerAsContainmentMaskEP10QQuickItemb")) {
      taken[37] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate24setLastFocusChangeReasonEN2Qt11FocusReasonE")) {
      taken[38] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate16getImplicitWidthEv")) {
      taken[39] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate17getImplicitHeightEv")) {
      taken[40] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate20implicitWidthChangedEv")) {
      taken[41] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate21implicitHeightChangedEv")) {
      taken[42] = call;
      return true;
    }
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate14accessibleRoleEv")) {
      taken[43] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate16transformChangedEP10QQuickItem")) {
      taken[44] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate18handlePointerEventEP13QPointerEventb")) {
      taken[45] = call;
      return true;
    }
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate22handleContextMenuEventEP17QContextMenuEvent")) {
      taken[46] = call;
      return true;
    }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate10setVisibleEb")) {
      taken[47] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate19createTransformNodeEv")) {
      taken[48] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate12mirrorChangeEv")) {
      taken[49] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate12dumpItemTreeEi")) {
      taken[50] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[51] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void QQuickTableViewPrivate::updatePolish()
  void updatePolish() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall0 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickTableViewPrivate::updatePolish();
  }

  //  void QQuickTableViewPrivate::fixup(AxisData &data, qreal minExtent,
  //      qreal maxExtent)
  void fixup(
      QQuickFlickablePrivate::AxisData &data,
      qreal minExtent,
      qreal maxExtent) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall1 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall1>(taken[1]);
      cuteCall(this, &data, minExtent, maxExtent, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickTableViewPrivate::fixup(data, minExtent, maxExtent);
  }

  //  void QQuickTableViewPrivate::initItemCallback(int modelIndex, QObject
  //      *item)
  void initItemCallback(int modelIndex, QObject *item) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall2 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall2>(taken[2]);
      cuteCall(this, modelIndex, item, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickTableViewPrivate::initItemCallback(modelIndex, item);
  }

  //  void QQuickTableViewPrivate::itemCreatedCallback(int modelIndex,
  //      QObject *object)
  void itemCreatedCallback(int modelIndex, QObject *object) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall3 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall3>(taken[3]);
      cuteCall(this, modelIndex, object, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickTableViewPrivate::itemCreatedCallback(modelIndex, object);
  }

  //  void QQuickTableViewPrivate::itemPooledCallback(int modelIndex,
  //      QObject *object)
  void itemPooledCallback(int modelIndex, QObject *object) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall4 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall4>(taken[4]);
      cuteCall(this, modelIndex, object, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickTableViewPrivate::itemPooledCallback(modelIndex, object);
  }

  //  void QQuickTableViewPrivate::itemReusedCallback(int modelIndex,
  //      QObject *object)
  void itemReusedCallback(int modelIndex, QObject *object) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall5 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall5>(taken[5]);
      cuteCall(this, modelIndex, object, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickTableViewPrivate::itemReusedCallback(modelIndex, object);
  }

  //  void QQuickTableViewPrivate::modelUpdated(const QQmlChangeSet
  //      &changeSet, bool reset)
  void modelUpdated(const QQmlChangeSet &changeSet, bool reset) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall6 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall6>(taken[6]);
      cuteCall(this, &changeSet, reset, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickTableViewPrivate::modelUpdated(changeSet, reset);
  }

  //  void QQuickTableViewPrivate::updateItemProperties(int flatIndex,
  //      QObject *object, bool init)
  void updateItemProperties(
      int flatIndex,
      QObject *object,
      bool init) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall7 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall7>(taken[7]);
      cuteCall(this, flatIndex, object, init, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickTableViewPrivate::updateItemProperties(flatIndex, object, init);
  }

  //  void QQuickTableViewPrivate::syncWithPendingChanges()
  void syncWithPendingChanges() override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall8 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall8>(taken[8]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickTableViewPrivate::syncWithPendingChanges();
  }

  //  void QQuickTableViewPrivate::syncDelegate()
  void syncDelegate() override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall9 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall9>(taken[9]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickTableViewPrivate::syncDelegate();
  }

  //  void QQuickTableViewPrivate::syncDelegateModelAccess()
  void syncDelegateModelAccess() override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall10 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall10>(taken[10]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickTableViewPrivate::syncDelegateModelAccess();
  }

  //  QVariant QQuickTableViewPrivate::modelImpl() const
  QVariant modelImpl() const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall11 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall11>(taken[11]);
      const QVariant * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQuickTableViewPrivate::modelImpl();
  }

  //  void QQuickTableViewPrivate::setModelImpl(const QVariant &newModel)
  void setModelImpl(const QVariant &newModel) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall12 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall12>(taken[12]);
      cuteCall(this, &newModel, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickTableViewPrivate::setModelImpl(newModel);
  }

  //  void QQuickTableViewPrivate::syncModel()
  void syncModel() override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall13 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall13>(taken[13]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickTableViewPrivate::syncModel();
  }

  //  void QQuickTableViewPrivate::syncSyncView()
  void syncSyncView() override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall14 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall14>(taken[14]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickTableViewPrivate::syncSyncView();
  }

  //  void QQuickTableViewPrivate::syncPositionView()
  void syncPositionView() override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall15 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall15>(taken[15]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickTableViewPrivate::syncPositionView();
  }

  //  QAbstractItemModel *QQuickTableViewPrivate::selectionSourceModel()
  QAbstractItemModel *selectionSourceModel() override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall16 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall16>(taken[16]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAbstractItemModel *>(cuteGiven);
    }
    return QQuickTableViewPrivate::selectionSourceModel();
  }

  //  QQuickItem *QQuickTableViewPrivate::selectionPointerHandlerTarget()
  //      const
  QQuickItem *selectionPointerHandlerTarget() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall17 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall17>(taken[17]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QQuickItem *>(cuteGiven);
    }
    return QQuickTableViewPrivate::selectionPointerHandlerTarget();
  }

  //  bool QQuickTableViewPrivate::hasSelection() const
  bool hasSelection() const override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall18 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall18>(taken[18]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickTableViewPrivate::hasSelection();
  }

  //  bool QQuickTableViewPrivate::startSelection(const QPointF &pos,
  //      Qt::KeyboardModifiers modifiers)
  bool startSelection(
      const QPointF &pos,
      Qt::KeyboardModifiers modifiers) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall19 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall19>(taken[19]);
      bool cuteGiven = cuteCall(this, &pos, static_cast<int>(modifiers.toInt()), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickTableViewPrivate::startSelection(pos, modifiers);
  }

  //  void QQuickTableViewPrivate::setSelectionStartPos(const QPointF &pos)
  void setSelectionStartPos(const QPointF &pos) override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall20 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall20>(taken[20]);
      cuteCall(this, &pos, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickTableViewPrivate::setSelectionStartPos(pos);
  }

  //  void QQuickTableViewPrivate::setSelectionEndPos(const QPointF &pos)
  void setSelectionEndPos(const QPointF &pos) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall21 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall21>(taken[21]);
      cuteCall(this, &pos, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickTableViewPrivate::setSelectionEndPos(pos);
  }

  //  void QQuickTableViewPrivate::clearSelection()
  void clearSelection() override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall22 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall22>(taken[22]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickTableViewPrivate::clearSelection();
  }

  //  void QQuickTableViewPrivate::normalizeSelection()
  void normalizeSelection() override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall23 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall23>(taken[23]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickTableViewPrivate::normalizeSelection();
  }

  //  QRectF QQuickTableViewPrivate::selectionRectangle() const
  QRectF selectionRectangle() const override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall24 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall24>(taken[24]);
      const QRectF * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQuickTableViewPrivate::selectionRectangle();
  }

  //  QSizeF QQuickTableViewPrivate::scrollTowardsPoint(const QPointF &pos,
  //      const QSizeF &step)
  QSizeF scrollTowardsPoint(
      const QPointF &pos,
      const QSizeF &step) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall25 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall25>(taken[25]);
      const QSizeF * cuteGiven = cuteCall(this, &pos, &step, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQuickTableViewPrivate::scrollTowardsPoint(pos, step);
  }

  //  void QQuickTableViewPrivate::updateSelection(const QRect
  //      &oldSelection, const QRect &newSelection)
  void updateSelection(
      const QRect &oldSelection,
      const QRect &newSelection) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall26 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall26>(taken[26]);
      cuteCall(this, &oldSelection, &newSelection, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickTableViewPrivate::updateSelection(oldSelection, newSelection);
  }

  //  int QQuickTableViewPrivate::logicalRowIndex(const int visualIndex)
  //      const
  int logicalRowIndex(const int visualIndex) const override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall27 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall27>(taken[27]);
      int cuteGiven = cuteCall(this, visualIndex, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickTableViewPrivate::logicalRowIndex(visualIndex);
  }

  //  int QQuickTableViewPrivate::logicalColumnIndex(const int visualIndex)
  //      const
  int logicalColumnIndex(const int visualIndex) const override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall28 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall28>(taken[28]);
      int cuteGiven = cuteCall(this, visualIndex, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickTableViewPrivate::logicalColumnIndex(visualIndex);
  }

  //  int QQuickTableViewPrivate::visualRowIndex(const int logicalIndex)
  //      const
  int visualRowIndex(const int logicalIndex) const override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall29 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall29>(taken[29]);
      int cuteGiven = cuteCall(this, logicalIndex, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickTableViewPrivate::visualRowIndex(logicalIndex);
  }

  //  int QQuickTableViewPrivate::visualColumnIndex(const int logicalIndex)
  //      const
  int visualColumnIndex(const int logicalIndex) const override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall30 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall30>(taken[30]);
      int cuteGiven = cuteCall(this, logicalIndex, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickTableViewPrivate::visualColumnIndex(logicalIndex);
  }

  //  bool QQuickFlickablePrivate::flick(AxisData &data, qreal minExtent,
  //      qreal maxExtent, qreal vSize, QQuickTimeLineCallback::Callback
  //      fixupCallback, QEvent::Type eventType, qreal velocity)
  bool flick(
      QQuickFlickablePrivate::AxisData &data,
      qreal minExtent,
      qreal maxExtent,
      qreal vSize,
      QQuickTimeLineCallback::Callback fixupCallback,
      QEvent::Type eventType,
      qreal velocity) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall31 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall31>(taken[31]);
      bool cuteGiven = cuteCall(this, &data, minExtent, maxExtent, vSize, reinterpret_cast<void *>(fixupCallback), static_cast<int>(eventType), velocity, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickFlickablePrivate::flick(data, minExtent, maxExtent, vSize, fixupCallback, eventType, velocity);
  }

  //  void QQuickFlickablePrivate::itemGeometryChanged(QQuickItem *a0,
  //      QQuickGeometryChange a1, const QRectF &a2)
  void itemGeometryChanged(
      QQuickItem *a0,
      QQuickGeometryChange a1,
      const QRectF &a2) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall32 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall32>(taken[32]);
      cuteCall(this, a0, &a1, &a2, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickFlickablePrivate::itemGeometryChanged(a0, a1, a2);
  }

  //  void QQuickFlickablePrivate::addPointerHandler(QQuickPointerHandler
  //      *h)
  void addPointerHandler(QQuickPointerHandler *h) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall33 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall33>(taken[33]);
      cuteCall(this, h, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickFlickablePrivate::addPointerHandler(h);
  }

  //  bool QQuickFlickablePrivate::wantsPointerEvent(const QPointerEvent
  //      *a0)
  bool wantsPointerEvent(const QPointerEvent *a0) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall34 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall34>(taken[34]);
      bool cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickFlickablePrivate::wantsPointerEvent(a0);
  }

  //  void QQuickItemPrivate::removePointerHandler(QQuickPointerHandler *h)
  void removePointerHandler(QQuickPointerHandler *h) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall35 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall35>(taken[35]);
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
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall36 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall36>(taken[36]);
      void * cuteGiven = cuteCall(this, attachedType, &cuteHandled);
      if (cuteHandled) return static_cast<QtPrivate::QQuickAttachedPropertyPropagator *>(cuteGiven);
    }
    return QQuickItemPrivate::attachedPropertyPropagator_parent(attachedType);
  }

  //  void QQuickItemPrivate::registerAsContainmentMask(QQuickItem *a0,
  //      bool a1)
  void registerAsContainmentMask(QQuickItem *a0, bool a1) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall37 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall37>(taken[37]);
      cuteCall(this, a0, a1, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItemPrivate::registerAsContainmentMask(a0, a1);
  }

  //  bool QQuickItemPrivate::setLastFocusChangeReason(Qt::FocusReason
  //      reason)
  bool setLastFocusChangeReason(Qt::FocusReason reason) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall38 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall38>(taken[38]);
      bool cuteGiven = cuteCall(this, static_cast<int>(reason), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickItemPrivate::setLastFocusChangeReason(reason);
  }

  //  qreal QQuickItemPrivate::getImplicitWidth() const
  qreal getImplicitWidth() const override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall39 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall39>(taken[39]);
      qreal cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickItemPrivate::getImplicitWidth();
  }

  //  qreal QQuickItemPrivate::getImplicitHeight() const
  qreal getImplicitHeight() const override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall40 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall40>(taken[40]);
      qreal cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickItemPrivate::getImplicitHeight();
  }

  //  void QQuickItemPrivate::implicitWidthChanged()
  void implicitWidthChanged() override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall41 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall41>(taken[41]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItemPrivate::implicitWidthChanged();
  }

  //  void QQuickItemPrivate::implicitHeightChanged()
  void implicitHeightChanged() override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall42 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall42>(taken[42]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItemPrivate::implicitHeightChanged();
  }

#if QT_CONFIG(accessibility)
  //  QAccessible::Role QQuickItemPrivate::accessibleRole() const
  QAccessible::Role accessibleRole() const override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall43 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall43>(taken[43]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAccessible::Role>(cuteGiven);
    }
    return QQuickItemPrivate::accessibleRole();
  }
#endif  // QT_CONFIG(accessibility)

  //  bool QQuickItemPrivate::transformChanged(QQuickItem *transformedItem)
  bool transformChanged(QQuickItem *transformedItem) override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall44 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall44>(taken[44]);
      bool cuteGiven = cuteCall(this, transformedItem, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickItemPrivate::transformChanged(transformedItem);
  }

  //  bool QQuickItemPrivate::handlePointerEvent(QPointerEvent *a0, bool
  //      avoidGrabbers)
  bool handlePointerEvent(QPointerEvent *a0, bool avoidGrabbers) override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall45 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall45>(taken[45]);
      bool cuteGiven = cuteCall(this, a0, avoidGrabbers, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickItemPrivate::handlePointerEvent(a0, avoidGrabbers);
  }

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
  //  bool QQuickItemPrivate::handleContextMenuEvent(QContextMenuEvent
  //      *event)
  bool handleContextMenuEvent(QContextMenuEvent *event) override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall46 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall46>(taken[46]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickItemPrivate::handleContextMenuEvent(event);
  }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

  //  void QQuickItemPrivate::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall47 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall47>(taken[47]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItemPrivate::setVisible(visible);
  }

  //  QSGTransformNode *QQuickItemPrivate::createTransformNode()
  QSGTransformNode *createTransformNode() override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall48 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall48>(taken[48]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QSGTransformNode *>(cuteGiven);
    }
    return QQuickItemPrivate::createTransformNode();
  }

  //  void QQuickItemPrivate::mirrorChange()
  void mirrorChange() override {
    if (taken[49]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall49 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall49>(taken[49]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItemPrivate::mirrorChange();
  }

  //  void QQuickItemPrivate::dumpItemTree(int indent) const
  void dumpItemTree(int indent) const override {
    if (taken[50]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall50 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall50>(taken[50]);
      cuteCall(this, indent, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItemPrivate::dumpItemTree(indent);
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[51]) {
      int cuteHandled = 0;
      CuteQQuickTableViewPrivateCall51 cuteCall = reinterpret_cast<CuteQQuickTableViewPrivateCall51>(taken[51]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickTableView *QQuickTableViewPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickTableView *ritual_ZN22QQuickTableViewPrivate6q_funcEv(
    QQuickTableViewPrivate *self) {
  return self->q_func();
}

//  const QQuickTableView *QQuickTableViewPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickTableView *ritual_ZNK22QQuickTableViewPrivate6q_funcEv(
    const QQuickTableViewPrivate *self) {
  return self->q_func();
}

//  QQuickTableViewPrivate::QQuickTableViewPrivate()
extern "C" Q_DECL_EXPORT
QQuickTableViewPrivate *ritual_ZN22QQuickTableViewPrivateC1Ev() {
  return new CuteQQuickTableViewPrivate();
}

//  QQuickTableViewPrivate::~QQuickTableViewPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivateD1Ev(QQuickTableViewPrivate *self) {
  delete self;
}

//  QQuickTableViewPrivate *QQuickTableViewPrivate::get(QQuickTableView *q)
extern "C" Q_DECL_EXPORT
QQuickTableViewPrivate *ritual_ZN22QQuickTableViewPrivate3getEP15QQuickTableView(
    QQuickTableView *q) {
  return QQuickTableViewPrivate::get(q);
}

//  void QQuickTableViewPrivate::updatePolish()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate12updatePolishEv(
    QQuickTableViewPrivate *self) {
  self->updatePolish();
}

//  void QQuickTableViewPrivate::fixup(AxisData &data, qreal minExtent, qreal
//      maxExtent)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate5fixupERN22QQuickFlickablePrivate8AxisDataEdd(
    QQuickTableViewPrivate *self,
    QQuickFlickablePrivate::AxisData *data,
    qreal minExtent,
    qreal maxExtent) {
  self->fixup(*data, minExtent, maxExtent);
}

//  std::vector<SectionData>
//      &QQuickTableViewPrivate::visualIndicesForOrientation(Qt::Orientation
//      orientation)
extern "C" Q_DECL_EXPORT
std::vector<QQuickTableViewPrivate::SectionData> *ritual_ZN22QQuickTableViewPrivate27visualIndicesForOrientationEN2Qt11OrientationE(
    QQuickTableViewPrivate *self,
    Qt::Orientation orientation) {
  return &(self->visualIndicesForOrientation(orientation));
}

//  std::vector<SectionData>
//      &QQuickTableViewPrivate::logicalIndicesForOrientation(Qt::Orientation
//      orientation)
extern "C" Q_DECL_EXPORT
std::vector<QQuickTableViewPrivate::SectionData> *ritual_ZN22QQuickTableViewPrivate28logicalIndicesForOrientationEN2Qt11OrientationE(
    QQuickTableViewPrivate *self,
    Qt::Orientation orientation) {
  return &(self->logicalIndicesForOrientation(orientation));
}

//  void QQuickTableViewPrivate::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate4initEv(QQuickTableViewPrivate *self) {
  self->init();
}

//  QQuickTableViewAttached *QQuickTableViewPrivate::getAttachedObject(const
//      QObject *object) const
extern "C" Q_DECL_EXPORT
QQuickTableViewAttached *ritual_ZNK22QQuickTableViewPrivate17getAttachedObjectEPK7QObject(
    const QQuickTableViewPrivate *self,
    const QObject *object) {
  return self->getAttachedObject(object);
}

//  int QQuickTableViewPrivate::modelIndexAtCell(const QPoint &cell) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QQuickTableViewPrivate16modelIndexAtCellERK6QPoint(
    const QQuickTableViewPrivate *self,
    const QPoint *cell) {
  return self->modelIndexAtCell(*cell);
}

//  QPoint QQuickTableViewPrivate::cellAtModelIndex(int modelIndex) const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK22QQuickTableViewPrivate16cellAtModelIndexEi(
    const QQuickTableViewPrivate *self,
    int modelIndex) {
  return new QPoint(self->cellAtModelIndex(modelIndex));
}

//  int QQuickTableViewPrivate::modelIndexToCellIndex(const QModelIndex
//      &modelIndex, bool visualIndex) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QQuickTableViewPrivate21modelIndexToCellIndexERK11QModelIndexb(
    const QQuickTableViewPrivate *self,
    const QModelIndex *modelIndex,
    bool visualIndex) {
  return self->modelIndexToCellIndex(*modelIndex, visualIndex);
}

//  bool QQuickTableViewPrivate::cellIsValid(const QPoint &cell) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QQuickTableViewPrivate11cellIsValidERK6QPoint(
    const QQuickTableViewPrivate *self,
    const QPoint *cell) {
  return self->cellIsValid(*cell);
}

//  qreal QQuickTableViewPrivate::sizeHintForColumn(int column) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK22QQuickTableViewPrivate17sizeHintForColumnEi(
    const QQuickTableViewPrivate *self,
    int column) {
  return self->sizeHintForColumn(column);
}

//  qreal QQuickTableViewPrivate::sizeHintForRow(int row) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK22QQuickTableViewPrivate14sizeHintForRowEi(
    const QQuickTableViewPrivate *self,
    int row) {
  return self->sizeHintForRow(row);
}

//  QSize QQuickTableViewPrivate::calculateTableSize()
extern "C" Q_DECL_EXPORT
QSize *ritual_ZN22QQuickTableViewPrivate18calculateTableSizeEv(
    QQuickTableViewPrivate *self) {
  return new QSize(self->calculateTableSize());
}

//  bool QQuickTableViewPrivate::isColumnHidden(int column) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QQuickTableViewPrivate14isColumnHiddenEi(
    const QQuickTableViewPrivate *self,
    int column) {
  return self->isColumnHidden(column);
}

//  bool QQuickTableViewPrivate::isRowHidden(int row) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QQuickTableViewPrivate11isRowHiddenEi(
    const QQuickTableViewPrivate *self,
    int row) {
  return self->isRowHidden(row);
}

//  qreal QQuickTableViewPrivate::getColumnLayoutWidth(int column)
extern "C" Q_DECL_EXPORT
qreal ritual_ZN22QQuickTableViewPrivate20getColumnLayoutWidthEi(
    QQuickTableViewPrivate *self,
    int column) {
  return self->getColumnLayoutWidth(column);
}

//  qreal QQuickTableViewPrivate::getRowLayoutHeight(int row)
extern "C" Q_DECL_EXPORT
qreal ritual_ZN22QQuickTableViewPrivate18getRowLayoutHeightEi(
    QQuickTableViewPrivate *self,
    int row) {
  return self->getRowLayoutHeight(row);
}

//  qreal QQuickTableViewPrivate::getColumnWidth(int column) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK22QQuickTableViewPrivate14getColumnWidthEi(
    const QQuickTableViewPrivate *self,
    int column) {
  return self->getColumnWidth(column);
}

//  qreal QQuickTableViewPrivate::getRowHeight(int row) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK22QQuickTableViewPrivate12getRowHeightEi(
    const QQuickTableViewPrivate *self,
    int row) {
  return self->getRowHeight(row);
}

//  qreal QQuickTableViewPrivate::getEffectiveRowY(int row) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK22QQuickTableViewPrivate16getEffectiveRowYEi(
    const QQuickTableViewPrivate *self,
    int row) {
  return self->getEffectiveRowY(row);
}

//  qreal QQuickTableViewPrivate::getEffectiveRowHeight(int row) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK22QQuickTableViewPrivate21getEffectiveRowHeightEi(
    const QQuickTableViewPrivate *self,
    int row) {
  return self->getEffectiveRowHeight(row);
}

//  qreal QQuickTableViewPrivate::getEffectiveColumnX(int column) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK22QQuickTableViewPrivate19getEffectiveColumnXEi(
    const QQuickTableViewPrivate *self,
    int column) {
  return self->getEffectiveColumnX(column);
}

//  qreal QQuickTableViewPrivate::getEffectiveColumnWidth(int column) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK22QQuickTableViewPrivate23getEffectiveColumnWidthEi(
    const QQuickTableViewPrivate *self,
    int column) {
  return self->getEffectiveColumnWidth(column);
}

//  qreal QQuickTableViewPrivate::getAlignmentContentX(int column,
//      Qt::Alignment alignment, const qreal offset, const QRectF &subRect)
extern "C" Q_DECL_EXPORT
qreal ritual_ZN22QQuickTableViewPrivate20getAlignmentContentXEi6QFlagsIN2Qt13AlignmentFlagEEdRK6QRectF(
    QQuickTableViewPrivate *self,
    int column,
    int alignment,
    qreal offset,
    const QRectF *subRect) {
  return self->getAlignmentContentX(
      column,
      QFlags<Qt::AlignmentFlag>::fromInt(alignment),
      offset,
      *subRect);
}

//  qreal QQuickTableViewPrivate::getAlignmentContentY(int row, Qt::Alignment
//      alignment, const qreal offset, const QRectF &subRect)
extern "C" Q_DECL_EXPORT
qreal ritual_ZN22QQuickTableViewPrivate20getAlignmentContentYEi6QFlagsIN2Qt13AlignmentFlagEEdRK6QRectF(
    QQuickTableViewPrivate *self,
    int row,
    int alignment,
    qreal offset,
    const QRectF *subRect) {
  return self->getAlignmentContentY(
      row,
      QFlags<Qt::AlignmentFlag>::fromInt(alignment),
      offset,
      *subRect);
}

//  int QQuickTableViewPrivate::topRow() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QQuickTableViewPrivate6topRowEv(
    const QQuickTableViewPrivate *self) {
  return self->topRow();
}

//  int QQuickTableViewPrivate::bottomRow() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QQuickTableViewPrivate9bottomRowEv(
    const QQuickTableViewPrivate *self) {
  return self->bottomRow();
}

//  int QQuickTableViewPrivate::leftColumn() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QQuickTableViewPrivate10leftColumnEv(
    const QQuickTableViewPrivate *self) {
  return self->leftColumn();
}

//  int QQuickTableViewPrivate::rightColumn() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QQuickTableViewPrivate11rightColumnEv(
    const QQuickTableViewPrivate *self) {
  return self->rightColumn();
}

//  QQuickTableView *QQuickTableViewPrivate::rootSyncView() const
extern "C" Q_DECL_EXPORT
QQuickTableView *ritual_ZNK22QQuickTableViewPrivate12rootSyncViewEv(
    const QQuickTableViewPrivate *self) {
  return self->rootSyncView();
}

//  bool QQuickTableViewPrivate::updateTableRecursive()
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QQuickTableViewPrivate20updateTableRecursiveEv(
    QQuickTableViewPrivate *self) {
  return self->updateTableRecursive();
}

//  bool QQuickTableViewPrivate::updateTable()
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QQuickTableViewPrivate11updateTableEv(
    QQuickTableViewPrivate *self) {
  return self->updateTable();
}

//  void QQuickTableViewPrivate::relayoutTableItems()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate18relayoutTableItemsEv(
    QQuickTableViewPrivate *self) {
  self->relayoutTableItems();
}

//  void QQuickTableViewPrivate::layoutVerticalEdge(Qt::Edge tableEdge)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate18layoutVerticalEdgeEN2Qt4EdgeE(
    QQuickTableViewPrivate *self,
    Qt::Edge tableEdge) {
  self->layoutVerticalEdge(tableEdge);
}

//  void QQuickTableViewPrivate::layoutHorizontalEdge(Qt::Edge tableEdge)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate20layoutHorizontalEdgeEN2Qt4EdgeE(
    QQuickTableViewPrivate *self,
    Qt::Edge tableEdge) {
  self->layoutHorizontalEdge(tableEdge);
}

//  void QQuickTableViewPrivate::layoutTopLeftItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate17layoutTopLeftItemEv(
    QQuickTableViewPrivate *self) {
  self->layoutTopLeftItem();
}

//  void QQuickTableViewPrivate::layoutTableEdgeFromLoadRequest()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate30layoutTableEdgeFromLoadRequestEv(
    QQuickTableViewPrivate *self) {
  self->layoutTableEdgeFromLoadRequest();
}

//  void QQuickTableViewPrivate::updateContentWidth()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate18updateContentWidthEv(
    QQuickTableViewPrivate *self) {
  self->updateContentWidth();
}

//  void QQuickTableViewPrivate::updateContentHeight()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate19updateContentHeightEv(
    QQuickTableViewPrivate *self) {
  self->updateContentHeight();
}

//  void QQuickTableViewPrivate::updateAverageColumnWidth()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate24updateAverageColumnWidthEv(
    QQuickTableViewPrivate *self) {
  self->updateAverageColumnWidth();
}

//  void QQuickTableViewPrivate::updateAverageRowHeight()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate22updateAverageRowHeightEv(
    QQuickTableViewPrivate *self) {
  self->updateAverageRowHeight();
}

//  RebuildOptions QQuickTableViewPrivate::checkForVisibilityChanges()
extern "C" Q_DECL_EXPORT
int ritual_ZN22QQuickTableViewPrivate25checkForVisibilityChangesEv(
    QQuickTableViewPrivate *self) {
  return static_cast<int>(self->checkForVisibilityChanges().toInt());
}

//  void QQuickTableViewPrivate::forceLayout(bool immediate)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate11forceLayoutEb(
    QQuickTableViewPrivate *self,
    bool immediate) {
  self->forceLayout(immediate);
}

//  void QQuickTableViewPrivate::updateExtents()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate13updateExtentsEv(
    QQuickTableViewPrivate *self) {
  self->updateExtents();
}

//  void QQuickTableViewPrivate::syncLoadedTableRectFromLoadedTable()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate34syncLoadedTableRectFromLoadedTableEv(
    QQuickTableViewPrivate *self) {
  self->syncLoadedTableRectFromLoadedTable();
}

//  void QQuickTableViewPrivate::syncLoadedTableFromLoadRequest()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate30syncLoadedTableFromLoadRequestEv(
    QQuickTableViewPrivate *self) {
  self->syncLoadedTableFromLoadRequest();
}

//  int QQuickTableViewPrivate::nextVisibleEdgeIndex(Qt::Edge edge, int
//      startIndex) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QQuickTableViewPrivate20nextVisibleEdgeIndexEN2Qt4EdgeEi(
    const QQuickTableViewPrivate *self,
    Qt::Edge edge,
    int startIndex) {
  return self->nextVisibleEdgeIndex(edge, startIndex);
}

//  int
//      QQuickTableViewPrivate::nextVisibleEdgeIndexAroundLoadedTable(Qt::Edg
//      e edge) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QQuickTableViewPrivate37nextVisibleEdgeIndexAroundLoadedTableEN2Qt4EdgeE(
    const QQuickTableViewPrivate *self,
    Qt::Edge edge) {
  return self->nextVisibleEdgeIndexAroundLoadedTable(edge);
}

//  bool QQuickTableViewPrivate::atTableEnd(Qt::Edge edge) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QQuickTableViewPrivate10atTableEndEN2Qt4EdgeE(
    const QQuickTableViewPrivate *self,
    Qt::Edge edge) {
  return self->atTableEnd(edge);
}

//  bool QQuickTableViewPrivate::atTableEnd(Qt::Edge edge, int startIndex)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QQuickTableViewPrivate10atTableEndEN2Qt4EdgeEi(
    const QQuickTableViewPrivate *self,
    Qt::Edge edge,
    int startIndex) {
  return self->atTableEnd(edge, startIndex);
}

//  int QQuickTableViewPrivate::edgeToArrayIndex(Qt::Edge edge) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QQuickTableViewPrivate16edgeToArrayIndexEN2Qt4EdgeE(
    const QQuickTableViewPrivate *self,
    Qt::Edge edge) {
  return self->edgeToArrayIndex(edge);
}

//  void QQuickTableViewPrivate::clearEdgeSizeCache()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate18clearEdgeSizeCacheEv(
    QQuickTableViewPrivate *self) {
  self->clearEdgeSizeCache();
}

//  bool QQuickTableViewPrivate::canLoadTableEdge(Qt::Edge tableEdge, const
//      QRectF fillRect) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QQuickTableViewPrivate16canLoadTableEdgeEN2Qt4EdgeE6QRectF(
    const QQuickTableViewPrivate *self,
    Qt::Edge tableEdge,
    const QRectF *fillRect) {
  return self->canLoadTableEdge(tableEdge, *fillRect);
}

//  bool QQuickTableViewPrivate::canUnloadTableEdge(Qt::Edge tableEdge, const
//      QRectF fillRect) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QQuickTableViewPrivate18canUnloadTableEdgeEN2Qt4EdgeE6QRectF(
    const QQuickTableViewPrivate *self,
    Qt::Edge tableEdge,
    const QRectF *fillRect) {
  return self->canUnloadTableEdge(tableEdge, *fillRect);
}

//  Qt::Edge QQuickTableViewPrivate::nextEdgeToLoad(const QRectF rect)
extern "C" Q_DECL_EXPORT
Qt::Edge ritual_ZN22QQuickTableViewPrivate14nextEdgeToLoadE6QRectF(
    QQuickTableViewPrivate *self,
    const QRectF *rect) {
  return self->nextEdgeToLoad(*rect);
}

//  Qt::Edge QQuickTableViewPrivate::nextEdgeToUnload(const QRectF rect)
extern "C" Q_DECL_EXPORT
Qt::Edge ritual_ZN22QQuickTableViewPrivate16nextEdgeToUnloadE6QRectF(
    QQuickTableViewPrivate *self,
    const QRectF *rect) {
  return self->nextEdgeToUnload(*rect);
}

//  qreal QQuickTableViewPrivate::cellWidth(const QPoint &cell) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK22QQuickTableViewPrivate9cellWidthERK6QPoint(
    const QQuickTableViewPrivate *self,
    const QPoint *cell) {
  return self->cellWidth(*cell);
}

//  qreal QQuickTableViewPrivate::cellHeight(const QPoint &cell) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK22QQuickTableViewPrivate10cellHeightERK6QPoint(
    const QQuickTableViewPrivate *self,
    const QPoint *cell) {
  return self->cellHeight(*cell);
}

//  FxTableItem *QQuickTableViewPrivate::loadedTableItem(const QPoint &cell)
//      const
extern "C" Q_DECL_EXPORT
FxTableItem *ritual_ZNK22QQuickTableViewPrivate15loadedTableItemERK6QPoint(
    const QQuickTableViewPrivate *self,
    const QPoint *cell) {
  return self->loadedTableItem(*cell);
}

//  FxTableItem *QQuickTableViewPrivate::createFxTableItem(const QPoint
//      &cell, QQmlIncubator::IncubationMode incubationMode)
extern "C" Q_DECL_EXPORT
FxTableItem *ritual_ZN22QQuickTableViewPrivate17createFxTableItemERK6QPointN13QQmlIncubator14IncubationModeE(
    QQuickTableViewPrivate *self,
    const QPoint *cell,
    QQmlIncubator::IncubationMode incubationMode) {
  return self->createFxTableItem(*cell, incubationMode);
}

//  FxTableItem *QQuickTableViewPrivate::loadFxTableItem(const QPoint &cell,
//      QQmlIncubator::IncubationMode incubationMode)
extern "C" Q_DECL_EXPORT
FxTableItem *ritual_ZN22QQuickTableViewPrivate15loadFxTableItemERK6QPointN13QQmlIncubator14IncubationModeE(
    QQuickTableViewPrivate *self,
    const QPoint *cell,
    QQmlIncubator::IncubationMode incubationMode) {
  return self->loadFxTableItem(*cell, incubationMode);
}

//  void QQuickTableViewPrivate::releaseItem(FxTableItem *fxTableItem,
//      QQmlTableInstanceModel::ReusableFlag reusableFlag)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate11releaseItemEP11FxTableItemN17QQmlInstanceModel12ReusableFlagE(
    QQuickTableViewPrivate *self,
    FxTableItem *fxTableItem,
    const QQmlTableInstanceModel::ReusableFlag *reusableFlag) {
  self->releaseItem(fxTableItem, *reusableFlag);
}

//  void QQuickTableViewPrivate::releaseLoadedItems(QQmlTableInstanceModel::R
//      eusableFlag reusableFlag)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate18releaseLoadedItemsEN17QQmlInstanceModel12ReusableFlagE(
    QQuickTableViewPrivate *self,
    const QQmlTableInstanceModel::ReusableFlag *reusableFlag) {
  self->releaseLoadedItems(*reusableFlag);
}

//  void QQuickTableViewPrivate::unloadItem(const QPoint &cell)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate10unloadItemERK6QPoint(
    QQuickTableViewPrivate *self,
    const QPoint *cell) {
  self->unloadItem(*cell);
}

//  void QQuickTableViewPrivate::loadEdge(Qt::Edge edge,
//      QQmlIncubator::IncubationMode incubationMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate8loadEdgeEN2Qt4EdgeEN13QQmlIncubator14IncubationModeE(
    QQuickTableViewPrivate *self,
    Qt::Edge edge,
    QQmlIncubator::IncubationMode incubationMode) {
  self->loadEdge(edge, incubationMode);
}

//  void QQuickTableViewPrivate::unloadEdge(Qt::Edge edge)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate10unloadEdgeEN2Qt4EdgeE(
    QQuickTableViewPrivate *self,
    Qt::Edge edge) {
  self->unloadEdge(edge);
}

//  void QQuickTableViewPrivate::loadAndUnloadVisibleEdges(QQmlIncubator::Inc
//      ubationMode incubationMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate25loadAndUnloadVisibleEdgesEN13QQmlIncubator14IncubationModeE(
    QQuickTableViewPrivate *self,
    QQmlIncubator::IncubationMode incubationMode) {
  self->loadAndUnloadVisibleEdges(incubationMode);
}

//  void QQuickTableViewPrivate::drainReusePoolAfterLoadRequest()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate30drainReusePoolAfterLoadRequestEv(
    QQuickTableViewPrivate *self) {
  self->drainReusePoolAfterLoadRequest();
}

//  void QQuickTableViewPrivate::processLoadRequest()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate18processLoadRequestEv(
    QQuickTableViewPrivate *self) {
  self->processLoadRequest();
}

//  void QQuickTableViewPrivate::processRebuildTable()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate19processRebuildTableEv(
    QQuickTableViewPrivate *self) {
  self->processRebuildTable();
}

//  bool QQuickTableViewPrivate::moveToNextRebuildState()
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QQuickTableViewPrivate22moveToNextRebuildStateEv(
    QQuickTableViewPrivate *self) {
  return self->moveToNextRebuildState();
}

//  void QQuickTableViewPrivate::calculateTopLeft(QPoint &topLeft, QPointF
//      &topLeftPos)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate16calculateTopLeftER6QPointR7QPointF(
    QQuickTableViewPrivate *self,
    QPoint *topLeft,
    QPointF *topLeftPos) {
  self->calculateTopLeft(*topLeft, *topLeftPos);
}

//  void QQuickTableViewPrivate::loadInitialTable()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate16loadInitialTableEv(
    QQuickTableViewPrivate *self) {
  self->loadInitialTable();
}

//  void QQuickTableViewPrivate::layoutAfterLoadingInitialTable()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate30layoutAfterLoadingInitialTableEv(
    QQuickTableViewPrivate *self) {
  self->layoutAfterLoadingInitialTable();
}

//  void QQuickTableViewPrivate::adjustViewportXAccordingToAlignment()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate35adjustViewportXAccordingToAlignmentEv(
    QQuickTableViewPrivate *self) {
  self->adjustViewportXAccordingToAlignment();
}

//  void QQuickTableViewPrivate::adjustViewportYAccordingToAlignment()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate35adjustViewportYAccordingToAlignmentEv(
    QQuickTableViewPrivate *self) {
  self->adjustViewportYAccordingToAlignment();
}

//  void QQuickTableViewPrivate::cancelOvershootAfterLayout()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate26cancelOvershootAfterLayoutEv(
    QQuickTableViewPrivate *self) {
  self->cancelOvershootAfterLayout();
}

//  void QQuickTableViewPrivate::scheduleRebuildTable(QQuickTableViewPrivate:
//      :RebuildOptions options)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate20scheduleRebuildTableE6QFlagsINS_13RebuildOptionEE(
    QQuickTableViewPrivate *self,
    int options) {
  self->scheduleRebuildTable(
      QFlags<QQuickTableViewPrivate::RebuildOption>::fromInt(options));
}

#if QT_CONFIG(cursor)
//  void QQuickTableViewPrivate::updateCursor()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate12updateCursorEv(
    QQuickTableViewPrivate *self) {
  self->updateCursor();
}
#endif  // QT_CONFIG(cursor)

//  void QQuickTableViewPrivate::updateEditItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate14updateEditItemEv(
    QQuickTableViewPrivate *self) {
  self->updateEditItem();
}

//  void QQuickTableViewPrivate::updateContentSize()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate17updateContentSizeEv(
    QQuickTableViewPrivate *self) {
  self->updateContentSize();
}

//  QTypeRevision QQuickTableViewPrivate::resolveImportVersion()
extern "C" Q_DECL_EXPORT
QTypeRevision *ritual_ZN22QQuickTableViewPrivate20resolveImportVersionEv(
    QQuickTableViewPrivate *self) {
  return new QTypeRevision(self->resolveImportVersion());
}

//  void QQuickTableViewPrivate::createWrapperModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate18createWrapperModelEv(
    QQuickTableViewPrivate *self) {
  self->createWrapperModel();
}

//  QAbstractItemModel *QQuickTableViewPrivate::qaim(QVariant modelAsVariant)
//      const
extern "C" Q_DECL_EXPORT
QAbstractItemModel *ritual_ZNK22QQuickTableViewPrivate4qaimE8QVariant(
    const QQuickTableViewPrivate *self,
    const QVariant *modelAsVariant) {
  return self->qaim(*modelAsVariant);
}

//  void QQuickTableViewPrivate::initItemCallback(int modelIndex, QObject
//      *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate16initItemCallbackEiP7QObject(
    QQuickTableViewPrivate *self,
    int modelIndex,
    QObject *item) {
  self->initItemCallback(modelIndex, item);
}

//  void QQuickTableViewPrivate::itemCreatedCallback(int modelIndex, QObject
//      *object)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate19itemCreatedCallbackEiP7QObject(
    QQuickTableViewPrivate *self,
    int modelIndex,
    QObject *object) {
  self->itemCreatedCallback(modelIndex, object);
}

//  void QQuickTableViewPrivate::itemPooledCallback(int modelIndex, QObject
//      *object)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate18itemPooledCallbackEiP7QObject(
    QQuickTableViewPrivate *self,
    int modelIndex,
    QObject *object) {
  self->itemPooledCallback(modelIndex, object);
}

//  void QQuickTableViewPrivate::itemReusedCallback(int modelIndex, QObject
//      *object)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate18itemReusedCallbackEiP7QObject(
    QQuickTableViewPrivate *self,
    int modelIndex,
    QObject *object) {
  self->itemReusedCallback(modelIndex, object);
}

//  void QQuickTableViewPrivate::modelUpdated(const QQmlChangeSet &changeSet,
//      bool reset)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate12modelUpdatedERK13QQmlChangeSetb(
    QQuickTableViewPrivate *self,
    const QQmlChangeSet *changeSet,
    bool reset) {
  self->modelUpdated(*changeSet, reset);
}

//  void QQuickTableViewPrivate::updateItemProperties(int flatIndex, QObject
//      *object, bool init)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate20updateItemPropertiesEiP7QObjectb(
    QQuickTableViewPrivate *self,
    int flatIndex,
    QObject *object,
    bool init) {
  self->updateItemProperties(flatIndex, object, init);
}

//  void QQuickTableViewPrivate::syncWithPendingChanges()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate22syncWithPendingChangesEv(
    QQuickTableViewPrivate *self) {
  self->syncWithPendingChanges();
}

//  void QQuickTableViewPrivate::syncDelegate()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate12syncDelegateEv(
    QQuickTableViewPrivate *self) {
  self->syncDelegate();
}

//  void QQuickTableViewPrivate::syncDelegateModelAccess()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate23syncDelegateModelAccessEv(
    QQuickTableViewPrivate *self) {
  self->syncDelegateModelAccess();
}

//  QVariant QQuickTableViewPrivate::modelImpl() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK22QQuickTableViewPrivate9modelImplEv(
    const QQuickTableViewPrivate *self) {
  return new QVariant(self->modelImpl());
}

//  void QQuickTableViewPrivate::setModelImpl(const QVariant &newModel)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate12setModelImplERK8QVariant(
    QQuickTableViewPrivate *self,
    const QVariant *newModel) {
  self->setModelImpl(*newModel);
}

//  void QQuickTableViewPrivate::syncModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate9syncModelEv(
    QQuickTableViewPrivate *self) {
  self->syncModel();
}

//  void QQuickTableViewPrivate::syncSyncView()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate12syncSyncViewEv(
    QQuickTableViewPrivate *self) {
  self->syncSyncView();
}

//  void QQuickTableViewPrivate::syncPositionView()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate16syncPositionViewEv(
    QQuickTableViewPrivate *self) {
  self->syncPositionView();
}

//  QAbstractItemModel *QQuickTableViewPrivate::selectionSourceModel()
extern "C" Q_DECL_EXPORT
QAbstractItemModel *ritual_ZN22QQuickTableViewPrivate20selectionSourceModelEv(
    QQuickTableViewPrivate *self) {
  return self->selectionSourceModel();
}

//  void QQuickTableViewPrivate::syncRebuildOptions()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate18syncRebuildOptionsEv(
    QQuickTableViewPrivate *self) {
  self->syncRebuildOptions();
}

//  void QQuickTableViewPrivate::connectToModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate14connectToModelEv(
    QQuickTableViewPrivate *self) {
  self->connectToModel();
}

//  void QQuickTableViewPrivate::disconnectFromModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate19disconnectFromModelEv(
    QQuickTableViewPrivate *self) {
  self->disconnectFromModel();
}

//  void QQuickTableViewPrivate::rowsMovedCallback(const QModelIndex &parent,
//      int start, int end, const QModelIndex &destination, int row)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate17rowsMovedCallbackERK11QModelIndexiiS2_i(
    QQuickTableViewPrivate *self,
    const QModelIndex *parent,
    int start,
    int end,
    const QModelIndex *destination,
    int row) {
  self->rowsMovedCallback(*parent, start, end, *destination, row);
}

//  void QQuickTableViewPrivate::columnsMovedCallback(const QModelIndex
//      &parent, int start, int end, const QModelIndex &destination, int
//      column)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate20columnsMovedCallbackERK11QModelIndexiiS2_i(
    QQuickTableViewPrivate *self,
    const QModelIndex *parent,
    int start,
    int end,
    const QModelIndex *destination,
    int column) {
  self->columnsMovedCallback(*parent, start, end, *destination, column);
}

//  void QQuickTableViewPrivate::rowsInsertedCallback(const QModelIndex
//      &parent, int begin, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate20rowsInsertedCallbackERK11QModelIndexii(
    QQuickTableViewPrivate *self,
    const QModelIndex *parent,
    int begin,
    int end) {
  self->rowsInsertedCallback(*parent, begin, end);
}

//  void QQuickTableViewPrivate::rowsRemovedCallback(const QModelIndex
//      &parent, int begin, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate19rowsRemovedCallbackERK11QModelIndexii(
    QQuickTableViewPrivate *self,
    const QModelIndex *parent,
    int begin,
    int end) {
  self->rowsRemovedCallback(*parent, begin, end);
}

//  void QQuickTableViewPrivate::columnsInsertedCallback(const QModelIndex
//      &parent, int begin, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate23columnsInsertedCallbackERK11QModelIndexii(
    QQuickTableViewPrivate *self,
    const QModelIndex *parent,
    int begin,
    int end) {
  self->columnsInsertedCallback(*parent, begin, end);
}

//  void QQuickTableViewPrivate::columnsRemovedCallback(const QModelIndex
//      &parent, int begin, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate22columnsRemovedCallbackERK11QModelIndexii(
    QQuickTableViewPrivate *self,
    const QModelIndex *parent,
    int begin,
    int end) {
  self->columnsRemovedCallback(*parent, begin, end);
}

//  void QQuickTableViewPrivate::layoutChangedCallback(const
//      QList<QPersistentModelIndex> &parents,
//      QAbstractItemModel::LayoutChangeHint hint)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate21layoutChangedCallbackERK5QListI21QPersistentModelIndexEN18QAbstractItemModel16LayoutChangeHintE(
    QQuickTableViewPrivate *self,
    const QList<QPersistentModelIndex> *parents,
    QAbstractItemModel::LayoutChangeHint hint) {
  self->layoutChangedCallback(*parents, hint);
}

//  void QQuickTableViewPrivate::modelResetCallback()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate18modelResetCallbackEv(
    QQuickTableViewPrivate *self) {
  self->modelResetCallback();
}

//  void QQuickTableViewPrivate::dataChangedCallback(const QModelIndex
//      &topLeft, const QModelIndex &bottomRight, const QList<int> &roles)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate19dataChangedCallbackERK11QModelIndexS2_RK5QListIiE(
    QQuickTableViewPrivate *self,
    const QModelIndex *topLeft,
    const QModelIndex *bottomRight,
    const QList<int> *roles) {
  self->dataChangedCallback(*topLeft, *bottomRight, *roles);
}

//  void QQuickTableViewPrivate::positionViewAtRow(int row, Qt::Alignment
//      alignment, qreal offset, const QRectF subRect)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate17positionViewAtRowEi6QFlagsIN2Qt13AlignmentFlagEEd6QRectF(
    QQuickTableViewPrivate *self,
    int row,
    int alignment,
    qreal offset,
    const QRectF *subRect) {
  self->positionViewAtRow(
      row,
      QFlags<Qt::AlignmentFlag>::fromInt(alignment),
      offset,
      *subRect);
}

//  void QQuickTableViewPrivate::positionViewAtColumn(int column,
//      Qt::Alignment alignment, qreal offset, const QRectF subRect)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate20positionViewAtColumnEi6QFlagsIN2Qt13AlignmentFlagEEd6QRectF(
    QQuickTableViewPrivate *self,
    int column,
    int alignment,
    qreal offset,
    const QRectF *subRect) {
  self->positionViewAtColumn(
      column,
      QFlags<Qt::AlignmentFlag>::fromInt(alignment),
      offset,
      *subRect);
}

//  bool QQuickTableViewPrivate::scrollToRow(int row, Qt::Alignment
//      alignment, qreal offset, const QRectF subRect)
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QQuickTableViewPrivate11scrollToRowEi6QFlagsIN2Qt13AlignmentFlagEEd6QRectF(
    QQuickTableViewPrivate *self,
    int row,
    int alignment,
    qreal offset,
    const QRectF *subRect) {
  return self->scrollToRow(
      row,
      QFlags<Qt::AlignmentFlag>::fromInt(alignment),
      offset,
      *subRect);
}

//  bool QQuickTableViewPrivate::scrollToColumn(int column, Qt::Alignment
//      alignment, qreal offset, const QRectF subRect)
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QQuickTableViewPrivate14scrollToColumnEi6QFlagsIN2Qt13AlignmentFlagEEd6QRectF(
    QQuickTableViewPrivate *self,
    int column,
    int alignment,
    qreal offset,
    const QRectF *subRect) {
  return self->scrollToColumn(
      column,
      QFlags<Qt::AlignmentFlag>::fromInt(alignment),
      offset,
      *subRect);
}

//  void QQuickTableViewPrivate::scheduleRebuildIfFastFlick()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate26scheduleRebuildIfFastFlickEv(
    QQuickTableViewPrivate *self) {
  self->scheduleRebuildIfFastFlick();
}

//  void QQuickTableViewPrivate::setLocalViewportX(qreal contentX)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate17setLocalViewportXEd(
    QQuickTableViewPrivate *self,
    qreal contentX) {
  self->setLocalViewportX(contentX);
}

//  void QQuickTableViewPrivate::setLocalViewportY(qreal contentY)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate17setLocalViewportYEd(
    QQuickTableViewPrivate *self,
    qreal contentY) {
  self->setLocalViewportY(contentY);
}

//  void QQuickTableViewPrivate::syncViewportRect()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate16syncViewportRectEv(
    QQuickTableViewPrivate *self) {
  self->syncViewportRect();
}

//  void QQuickTableViewPrivate::syncViewportPosRecursive()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate24syncViewportPosRecursiveEv(
    QQuickTableViewPrivate *self) {
  self->syncViewportPosRecursive();
}

//  bool QQuickTableViewPrivate::selectedInSelectionModel(const QPoint &cell)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QQuickTableViewPrivate24selectedInSelectionModelERK6QPoint(
    const QQuickTableViewPrivate *self,
    const QPoint *cell) {
  return self->selectedInSelectionModel(*cell);
}

//  void QQuickTableViewPrivate::selectionChangedInSelectionModel(const
//      QItemSelection &selected, const QItemSelection &deselected)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate32selectionChangedInSelectionModelERK14QItemSelectionS2_(
    QQuickTableViewPrivate *self,
    const QItemSelection *selected,
    const QItemSelection *deselected) {
  self->selectionChangedInSelectionModel(*selected, *deselected);
}

//  void QQuickTableViewPrivate::updateSelectedOnAllDelegateItems()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate32updateSelectedOnAllDelegateItemsEv(
    QQuickTableViewPrivate *self) {
  self->updateSelectedOnAllDelegateItems();
}

//  void QQuickTableViewPrivate::setSelectedOnDelegateItem(const QModelIndex
//      &modelIndex, bool select)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate25setSelectedOnDelegateItemERK11QModelIndexb(
    QQuickTableViewPrivate *self,
    const QModelIndex *modelIndex,
    bool select) {
  self->setSelectedOnDelegateItem(*modelIndex, select);
}

//  bool QQuickTableViewPrivate::currentInSelectionModel(const QPoint &cell)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QQuickTableViewPrivate23currentInSelectionModelERK6QPoint(
    const QQuickTableViewPrivate *self,
    const QPoint *cell) {
  return self->currentInSelectionModel(*cell);
}

//  void QQuickTableViewPrivate::currentChangedInSelectionModel(const
//      QModelIndex &current, const QModelIndex &previous)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate30currentChangedInSelectionModelERK11QModelIndexS2_(
    QQuickTableViewPrivate *self,
    const QModelIndex *current,
    const QModelIndex *previous) {
  self->currentChangedInSelectionModel(*current, *previous);
}

//  void QQuickTableViewPrivate::setCurrentOnDelegateItem(const QModelIndex
//      &index, bool isCurrent)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate24setCurrentOnDelegateItemERK11QModelIndexb(
    QQuickTableViewPrivate *self,
    const QModelIndex *index,
    bool isCurrent) {
  self->setCurrentOnDelegateItem(*index, isCurrent);
}

//  void QQuickTableViewPrivate::updateCurrentRowAndColumn()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate25updateCurrentRowAndColumnEv(
    QQuickTableViewPrivate *self) {
  self->updateCurrentRowAndColumn();
}

//  void QQuickTableViewPrivate::fetchMoreData()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate13fetchMoreDataEv(
    QQuickTableViewPrivate *self) {
  self->fetchMoreData();
}

//  QString QQuickTableViewPrivate::tableLayoutToString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK22QQuickTableViewPrivate19tableLayoutToStringEv(
    const QQuickTableViewPrivate *self) {
  return new QString(self->tableLayoutToString());
}

//  void QQuickTableViewPrivate::dumpTable() const
extern "C" Q_DECL_EXPORT
void ritual_ZNK22QQuickTableViewPrivate9dumpTableEv(
    const QQuickTableViewPrivate *self) {
  self->dumpTable();
}

//  void QQuickTableViewPrivate::setRequiredProperty(const char *property,
//      const QVariant &value, int serializedModelIndex, QObject *object,
//      bool init)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate19setRequiredPropertyEPKcRK8QVariantiP7QObjectb(
    QQuickTableViewPrivate *self,
    const char *property,
    const QVariant *value,
    int serializedModelIndex,
    QObject *object,
    bool init) {
  self->setRequiredProperty(
      property,
      *value,
      serializedModelIndex,
      object,
      init);
}

//  void QQuickTableViewPrivate::handleTap(const QQuickHandlerPoint &point)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate9handleTapERK18QQuickHandlerPoint(
    QQuickTableViewPrivate *self,
    const QQuickHandlerPoint *point) {
  self->handleTap(*point);
}

//  void QQuickTableViewPrivate::setCurrentIndexFromTap(const QPointF &pos)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate22setCurrentIndexFromTapERK7QPointF(
    QQuickTableViewPrivate *self,
    const QPointF *pos) {
  self->setCurrentIndexFromTap(*pos);
}

//  void QQuickTableViewPrivate::setCurrentIndex(const QPoint &cell)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate15setCurrentIndexERK6QPoint(
    QQuickTableViewPrivate *self,
    const QPoint *cell) {
  self->setCurrentIndex(*cell);
}

//  bool QQuickTableViewPrivate::setCurrentIndexFromKeyEvent(QKeyEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QQuickTableViewPrivate27setCurrentIndexFromKeyEventEP9QKeyEvent(
    QQuickTableViewPrivate *self,
    QKeyEvent *e) {
  return self->setCurrentIndexFromKeyEvent(e);
}

//  bool QQuickTableViewPrivate::canEdit(const QModelIndex tappedIndex, bool
//      warn)
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QQuickTableViewPrivate7canEditE11QModelIndexb(
    QQuickTableViewPrivate *self,
    const QModelIndex *tappedIndex,
    bool warn) {
  return self->canEdit(*tappedIndex, warn);
}

//  bool QQuickTableViewPrivate::editFromKeyEvent(QKeyEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QQuickTableViewPrivate16editFromKeyEventEP9QKeyEvent(
    QQuickTableViewPrivate *self,
    QKeyEvent *e) {
  return self->editFromKeyEvent(e);
}

//  void QQuickTableViewPrivate::closeEditorAndCommit()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate20closeEditorAndCommitEv(
    QQuickTableViewPrivate *self) {
  self->closeEditorAndCommit();
}

//  QObject
//      *QQuickTableViewPrivate::installEventFilterOnFocusObjectInsideEditIte
//      m()
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN22QQuickTableViewPrivate45installEventFilterOnFocusObjectInsideEditItemEv(
    QQuickTableViewPrivate *self) {
  return self->installEventFilterOnFocusObjectInsideEditItem();
}

//  QQuickItem *QQuickTableViewPrivate::selectionPointerHandlerTarget() const
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_ZNK22QQuickTableViewPrivate29selectionPointerHandlerTargetEv(
    const QQuickTableViewPrivate *self) {
  return self->selectionPointerHandlerTarget();
}

//  bool QQuickTableViewPrivate::hasSelection() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK22QQuickTableViewPrivate12hasSelectionEv(
    const QQuickTableViewPrivate *self) {
  return self->hasSelection();
}

//  bool QQuickTableViewPrivate::startSelection(const QPointF &pos,
//      Qt::KeyboardModifiers modifiers)
extern "C" Q_DECL_EXPORT
bool ritual_ZN22QQuickTableViewPrivate14startSelectionERK7QPointF6QFlagsIN2Qt16KeyboardModifierEE(
    QQuickTableViewPrivate *self,
    const QPointF *pos,
    int modifiers) {
  return self->startSelection(
      *pos,
      QFlags<Qt::KeyboardModifier>::fromInt(modifiers));
}

//  void QQuickTableViewPrivate::setSelectionStartPos(const QPointF &pos)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate20setSelectionStartPosERK7QPointF(
    QQuickTableViewPrivate *self,
    const QPointF *pos) {
  self->setSelectionStartPos(*pos);
}

//  void QQuickTableViewPrivate::setSelectionEndPos(const QPointF &pos)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate18setSelectionEndPosERK7QPointF(
    QQuickTableViewPrivate *self,
    const QPointF *pos) {
  self->setSelectionEndPos(*pos);
}

//  void QQuickTableViewPrivate::clearSelection()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate14clearSelectionEv(
    QQuickTableViewPrivate *self) {
  self->clearSelection();
}

//  void QQuickTableViewPrivate::normalizeSelection()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate18normalizeSelectionEv(
    QQuickTableViewPrivate *self) {
  self->normalizeSelection();
}

//  QRectF QQuickTableViewPrivate::selectionRectangle() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK22QQuickTableViewPrivate18selectionRectangleEv(
    const QQuickTableViewPrivate *self) {
  return new QRectF(self->selectionRectangle());
}

//  QSizeF QQuickTableViewPrivate::scrollTowardsPoint(const QPointF &pos,
//      const QSizeF &step)
extern "C" Q_DECL_EXPORT
QSizeF *ritual_ZN22QQuickTableViewPrivate18scrollTowardsPointERK7QPointFRK6QSizeF(
    QQuickTableViewPrivate *self,
    const QPointF *pos,
    const QSizeF *step) {
  return new QSizeF(self->scrollTowardsPoint(*pos, *step));
}

//  void QQuickTableViewPrivate::setCallback(std::function<void
//      (CallBackFlag)> func)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate11setCallbackESt8functionIFvN16QQuickSelectable12CallBackFlagEEE(
    QQuickTableViewPrivate *self,
    const std::function<void (QQuickSelectable::CallBackFlag)> *func) {
  self->setCallback(*func);
}

//  void QQuickTableViewPrivate::cancelSelectionTracking()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate23cancelSelectionTrackingEv(
    QQuickTableViewPrivate *self) {
  self->cancelSelectionTracking();
}

//  QPoint QQuickTableViewPrivate::clampedCellAtPos(const QPointF &pos) const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK22QQuickTableViewPrivate16clampedCellAtPosERK7QPointF(
    const QQuickTableViewPrivate *self,
    const QPointF *pos) {
  return new QPoint(self->clampedCellAtPos(*pos));
}

//  void QQuickTableViewPrivate::updateSelection(const QRect &oldSelection,
//      const QRect &newSelection)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate15updateSelectionERK5QRectS2_(
    QQuickTableViewPrivate *self,
    const QRect *oldSelection,
    const QRect *newSelection) {
  self->updateSelection(*oldSelection, *newSelection);
}

//  QRect QQuickTableViewPrivate::selection() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK22QQuickTableViewPrivate9selectionEv(
    const QQuickTableViewPrivate *self) {
  return new QRect(self->selection());
}

#if QT_CONFIG(quick_draganddrop)
//  void QQuickTableViewPrivate::initSectionDragHandler(Qt::Orientation
//      orientation)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate22initSectionDragHandlerEN2Qt11OrientationE(
    QQuickTableViewPrivate *self,
    Qt::Orientation orientation) {
  self->initSectionDragHandler(orientation);
}
#endif  // QT_CONFIG(quick_draganddrop)

#if QT_CONFIG(quick_draganddrop)
//  void QQuickTableViewPrivate::destroySectionDragHandler()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate25destroySectionDragHandlerEv(
    QQuickTableViewPrivate *self) {
  self->destroySectionDragHandler();
}
#endif  // QT_CONFIG(quick_draganddrop)

//  void QQuickTableViewPrivate::setActivePointerHandler(QQuickTableViewPoint
//      erHandler *handler)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate23setActivePointerHandlerEP29QQuickTableViewPointerHandler(
    QQuickTableViewPrivate *self,
    QQuickTableViewPointerHandler *handler) {
  self->setActivePointerHandler(handler);
}

//  QQuickTableViewPointerHandler
//      *QQuickTableViewPrivate::activePointerHandler() const
extern "C" Q_DECL_EXPORT
QQuickTableViewPointerHandler *ritual_ZNK22QQuickTableViewPrivate20activePointerHandlerEv(
    const QQuickTableViewPrivate *self) {
  return self->activePointerHandler();
}

//  void QQuickTableViewPrivate::moveSection(int source, int destination,
//      Qt::Orientation orientation)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate11moveSectionEiiN2Qt11OrientationE(
    QQuickTableViewPrivate *self,
    int source,
    int destination,
    Qt::Orientation orientation) {
  self->moveSection(source, destination, orientation);
}

//  void QQuickTableViewPrivate::initializeIndexMapping()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate22initializeIndexMappingEv(
    QQuickTableViewPrivate *self) {
  self->initializeIndexMapping();
}

//  void QQuickTableViewPrivate::clearIndexMapping()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate17clearIndexMappingEv(
    QQuickTableViewPrivate *self) {
  self->clearIndexMapping();
}

//  void QQuickTableViewPrivate::clearSection(Qt::Orientation orientation)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate12clearSectionEN2Qt11OrientationE(
    QQuickTableViewPrivate *self,
    Qt::Orientation orientation) {
  self->clearSection(orientation);
}

//  int QQuickTableViewPrivate::logicalRowIndex(const int visualIndex) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QQuickTableViewPrivate15logicalRowIndexEi(
    const QQuickTableViewPrivate *self,
    int visualIndex) {
  return self->logicalRowIndex(visualIndex);
}

//  int QQuickTableViewPrivate::logicalColumnIndex(const int visualIndex)
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QQuickTableViewPrivate18logicalColumnIndexEi(
    const QQuickTableViewPrivate *self,
    int visualIndex) {
  return self->logicalColumnIndex(visualIndex);
}

//  int QQuickTableViewPrivate::visualRowIndex(const int logicalIndex) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QQuickTableViewPrivate14visualRowIndexEi(
    const QQuickTableViewPrivate *self,
    int logicalIndex) {
  return self->visualRowIndex(logicalIndex);
}

//  int QQuickTableViewPrivate::visualColumnIndex(const int logicalIndex)
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QQuickTableViewPrivate17visualColumnIndexEi(
    const QQuickTableViewPrivate *self,
    int logicalIndex) {
  return self->visualColumnIndex(logicalIndex);
}

//  void QQuickTableViewPrivate::setContainsDragOnDelegateItem(const
//      QModelIndex &modelIndex, bool overlay)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QQuickTableViewPrivate29setContainsDragOnDelegateItemERK11QModelIndexb(
    QQuickTableViewPrivate *self,
    const QModelIndex *modelIndex,
    bool overlay) {
  self->setContainsDragOnDelegateItem(*modelIndex, overlay);
}

//  int QQuickTableViewPrivate::getEditCellIndex(const QModelIndex &index)
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK22QQuickTableViewPrivate16getEditCellIndexERK11QModelIndex(
    const QQuickTableViewPrivate *self,
    const QModelIndex *index) {
  return self->getEditCellIndex(*index);
}

//  QQuickTableViewPrivate as the QQuickSelectable it is built on
extern "C" Q_DECL_EXPORT
QQuickSelectable *ritual_cast_QQuickTableViewPrivate_QQuickSelectable(
    QQuickTableViewPrivate *self) {
  return static_cast<QQuickSelectable *>(self);
}

//  a Python function taken by a CuteQQuickTableViewPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickTableViewPrivate(
    QQuickTableViewPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickTableViewPrivate *>(self)->take(key, call);
}

//  void QQuickTableViewPrivate::updatePolish()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QQuickTableViewPrivate12updatePolishEv(
    QQuickTableViewPrivate *self) {
  self->QQuickTableViewPrivate::updatePolish();
}

//  void QQuickTableViewPrivate::initItemCallback(int modelIndex, QObject
//      *item)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QQuickTableViewPrivate16initItemCallbackEiP7QObject(
    QQuickTableViewPrivate *self,
    int modelIndex,
    QObject *item) {
  self->QQuickTableViewPrivate::initItemCallback(modelIndex, item);
}

//  void QQuickTableViewPrivate::itemCreatedCallback(int modelIndex, QObject
//      *object)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QQuickTableViewPrivate19itemCreatedCallbackEiP7QObject(
    QQuickTableViewPrivate *self,
    int modelIndex,
    QObject *object) {
  self->QQuickTableViewPrivate::itemCreatedCallback(modelIndex, object);
}

//  void QQuickTableViewPrivate::itemPooledCallback(int modelIndex, QObject
//      *object)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QQuickTableViewPrivate18itemPooledCallbackEiP7QObject(
    QQuickTableViewPrivate *self,
    int modelIndex,
    QObject *object) {
  self->QQuickTableViewPrivate::itemPooledCallback(modelIndex, object);
}

//  void QQuickTableViewPrivate::itemReusedCallback(int modelIndex, QObject
//      *object)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QQuickTableViewPrivate18itemReusedCallbackEiP7QObject(
    QQuickTableViewPrivate *self,
    int modelIndex,
    QObject *object) {
  self->QQuickTableViewPrivate::itemReusedCallback(modelIndex, object);
}

//  void QQuickTableViewPrivate::modelUpdated(const QQmlChangeSet &changeSet,
//      bool reset)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QQuickTableViewPrivate12modelUpdatedERK13QQmlChangeSetb(
    QQuickTableViewPrivate *self,
    const QQmlChangeSet *changeSet,
    bool reset) {
  self->QQuickTableViewPrivate::modelUpdated(*changeSet, reset);
}

//  void QQuickTableViewPrivate::updateItemProperties(int flatIndex, QObject
//      *object, bool init)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QQuickTableViewPrivate20updateItemPropertiesEiP7QObjectb(
    QQuickTableViewPrivate *self,
    int flatIndex,
    QObject *object,
    bool init) {
  self->QQuickTableViewPrivate::updateItemProperties(
      flatIndex,
      object,
      init);
}

//  void QQuickTableViewPrivate::syncWithPendingChanges()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QQuickTableViewPrivate22syncWithPendingChangesEv(
    QQuickTableViewPrivate *self) {
  self->QQuickTableViewPrivate::syncWithPendingChanges();
}

//  void QQuickTableViewPrivate::syncDelegate()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QQuickTableViewPrivate12syncDelegateEv(
    QQuickTableViewPrivate *self) {
  self->QQuickTableViewPrivate::syncDelegate();
}

//  void QQuickTableViewPrivate::syncDelegateModelAccess()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QQuickTableViewPrivate23syncDelegateModelAccessEv(
    QQuickTableViewPrivate *self) {
  self->QQuickTableViewPrivate::syncDelegateModelAccess();
}

//  QVariant QQuickTableViewPrivate::modelImpl() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_own_ZNK22QQuickTableViewPrivate9modelImplEv(
    const QQuickTableViewPrivate *self) {
  return new QVariant(self->QQuickTableViewPrivate::modelImpl());
}

//  void QQuickTableViewPrivate::setModelImpl(const QVariant &newModel)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QQuickTableViewPrivate12setModelImplERK8QVariant(
    QQuickTableViewPrivate *self,
    const QVariant *newModel) {
  self->QQuickTableViewPrivate::setModelImpl(*newModel);
}

//  void QQuickTableViewPrivate::syncModel()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QQuickTableViewPrivate9syncModelEv(
    QQuickTableViewPrivate *self) {
  self->QQuickTableViewPrivate::syncModel();
}

//  void QQuickTableViewPrivate::syncSyncView()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QQuickTableViewPrivate12syncSyncViewEv(
    QQuickTableViewPrivate *self) {
  self->QQuickTableViewPrivate::syncSyncView();
}

//  void QQuickTableViewPrivate::syncPositionView()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QQuickTableViewPrivate16syncPositionViewEv(
    QQuickTableViewPrivate *self) {
  self->QQuickTableViewPrivate::syncPositionView();
}

//  QAbstractItemModel *QQuickTableViewPrivate::selectionSourceModel()
extern "C" Q_DECL_EXPORT
QAbstractItemModel *ritual_own_ZN22QQuickTableViewPrivate20selectionSourceModelEv(
    QQuickTableViewPrivate *self) {
  return self->QQuickTableViewPrivate::selectionSourceModel();
}

//  QQuickItem *QQuickTableViewPrivate::selectionPointerHandlerTarget() const
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_own_ZNK22QQuickTableViewPrivate29selectionPointerHandlerTargetEv(
    const QQuickTableViewPrivate *self) {
  return self->QQuickTableViewPrivate::selectionPointerHandlerTarget();
}

//  bool QQuickTableViewPrivate::hasSelection() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK22QQuickTableViewPrivate12hasSelectionEv(
    const QQuickTableViewPrivate *self) {
  return self->QQuickTableViewPrivate::hasSelection();
}

//  bool QQuickTableViewPrivate::startSelection(const QPointF &pos,
//      Qt::KeyboardModifiers modifiers)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN22QQuickTableViewPrivate14startSelectionERK7QPointF6QFlagsIN2Qt16KeyboardModifierEE(
    QQuickTableViewPrivate *self,
    const QPointF *pos,
    int modifiers) {
  return self->QQuickTableViewPrivate::startSelection(
      *pos,
      QFlags<Qt::KeyboardModifier>::fromInt(modifiers));
}

//  void QQuickTableViewPrivate::setSelectionStartPos(const QPointF &pos)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QQuickTableViewPrivate20setSelectionStartPosERK7QPointF(
    QQuickTableViewPrivate *self,
    const QPointF *pos) {
  self->QQuickTableViewPrivate::setSelectionStartPos(*pos);
}

//  void QQuickTableViewPrivate::setSelectionEndPos(const QPointF &pos)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QQuickTableViewPrivate18setSelectionEndPosERK7QPointF(
    QQuickTableViewPrivate *self,
    const QPointF *pos) {
  self->QQuickTableViewPrivate::setSelectionEndPos(*pos);
}

//  void QQuickTableViewPrivate::clearSelection()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QQuickTableViewPrivate14clearSelectionEv(
    QQuickTableViewPrivate *self) {
  self->QQuickTableViewPrivate::clearSelection();
}

//  void QQuickTableViewPrivate::normalizeSelection()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QQuickTableViewPrivate18normalizeSelectionEv(
    QQuickTableViewPrivate *self) {
  self->QQuickTableViewPrivate::normalizeSelection();
}

//  QRectF QQuickTableViewPrivate::selectionRectangle() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK22QQuickTableViewPrivate18selectionRectangleEv(
    const QQuickTableViewPrivate *self) {
  return new QRectF(self->QQuickTableViewPrivate::selectionRectangle());
}

//  QSizeF QQuickTableViewPrivate::scrollTowardsPoint(const QPointF &pos,
//      const QSizeF &step)
extern "C" Q_DECL_EXPORT
QSizeF *ritual_own_ZN22QQuickTableViewPrivate18scrollTowardsPointERK7QPointFRK6QSizeF(
    QQuickTableViewPrivate *self,
    const QPointF *pos,
    const QSizeF *step) {
  return new QSizeF(
      self->QQuickTableViewPrivate::scrollTowardsPoint(
          *pos,
          *step));
}

//  void QQuickTableViewPrivate::updateSelection(const QRect &oldSelection,
//      const QRect &newSelection)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QQuickTableViewPrivate15updateSelectionERK5QRectS2_(
    QQuickTableViewPrivate *self,
    const QRect *oldSelection,
    const QRect *newSelection) {
  self->QQuickTableViewPrivate::updateSelection(
      *oldSelection,
      *newSelection);
}

//  int QQuickTableViewPrivate::logicalRowIndex(const int visualIndex) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK22QQuickTableViewPrivate15logicalRowIndexEi(
    const QQuickTableViewPrivate *self,
    int visualIndex) {
  return self->QQuickTableViewPrivate::logicalRowIndex(visualIndex);
}

//  int QQuickTableViewPrivate::logicalColumnIndex(const int visualIndex)
//      const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK22QQuickTableViewPrivate18logicalColumnIndexEi(
    const QQuickTableViewPrivate *self,
    int visualIndex) {
  return self->QQuickTableViewPrivate::logicalColumnIndex(visualIndex);
}

//  int QQuickTableViewPrivate::visualRowIndex(const int logicalIndex) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK22QQuickTableViewPrivate14visualRowIndexEi(
    const QQuickTableViewPrivate *self,
    int logicalIndex) {
  return self->QQuickTableViewPrivate::visualRowIndex(logicalIndex);
}

//  int QQuickTableViewPrivate::visualColumnIndex(const int logicalIndex)
//      const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK22QQuickTableViewPrivate17visualColumnIndexEi(
    const QQuickTableViewPrivate *self,
    int logicalIndex) {
  return self->QQuickTableViewPrivate::visualColumnIndex(logicalIndex);
}

#endif  // QT_CONFIG(quick_tableview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_tableview)
#include <QtQml/QtQml>
#include <QtQml/qjsvalue.h>
#include <QtCore/qmargins.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QHash<int, FxTableItem *>
//      QQuickTableViewPrivate::loadedItems
extern "C" Q_DECL_EXPORT
QHash<int, FxTableItem *> *ritual_get_22QQuickTableViewPrivate11loadedItems(
    QQuickTableViewPrivate *self) {
  return &self->loadedItems;
}

//  writes the data member QHash<int, FxTableItem *>
//      QQuickTableViewPrivate::loadedItems
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate11loadedItems(
    QQuickTableViewPrivate *self,
    const QHash<int, FxTableItem *> *value) {
  self->loadedItems = *value;
}

//  reads the data member QQmlInstanceModel * QQuickTableViewPrivate::model
extern "C" Q_DECL_EXPORT
QQmlInstanceModel *ritual_get_22QQuickTableViewPrivate5model(
    QQuickTableViewPrivate *self) {
  return self->model;
}

//  writes the data member QQmlInstanceModel * QQuickTableViewPrivate::model
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate5model(
    QQuickTableViewPrivate *self,
    QQmlInstanceModel *value) {
  self->model = value;
}

//  reads the data member QVariant QQuickTableViewPrivate::assignedModel
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_22QQuickTableViewPrivate13assignedModel(
    QQuickTableViewPrivate *self) {
  return &self->assignedModel;
}

//  writes the data member QVariant QQuickTableViewPrivate::assignedModel
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate13assignedModel(
    QQuickTableViewPrivate *self,
    const QVariant *value) {
  self->assignedModel = *value;
}

//  reads the data member QRectF QQuickTableViewPrivate::loadedTableOuterRect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_22QQuickTableViewPrivate20loadedTableOuterRect(
    QQuickTableViewPrivate *self) {
  return &self->loadedTableOuterRect;
}

//  writes the data member QRectF
//      QQuickTableViewPrivate::loadedTableOuterRect
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate20loadedTableOuterRect(
    QQuickTableViewPrivate *self,
    const QRectF *value) {
  self->loadedTableOuterRect = *value;
}

//  reads the data member QRectF QQuickTableViewPrivate::loadedTableInnerRect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_22QQuickTableViewPrivate20loadedTableInnerRect(
    QQuickTableViewPrivate *self) {
  return &self->loadedTableInnerRect;
}

//  writes the data member QRectF
//      QQuickTableViewPrivate::loadedTableInnerRect
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate20loadedTableInnerRect(
    QQuickTableViewPrivate *self,
    const QRectF *value) {
  self->loadedTableInnerRect = *value;
}

//  reads the data member QPointF QQuickTableViewPrivate::origin
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_22QQuickTableViewPrivate6origin(
    QQuickTableViewPrivate *self) {
  return &self->origin;
}

//  writes the data member QPointF QQuickTableViewPrivate::origin
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate6origin(
    QQuickTableViewPrivate *self,
    const QPointF *value) {
  self->origin = *value;
}

//  reads the data member QSizeF QQuickTableViewPrivate::endExtent
extern "C" Q_DECL_EXPORT
QSizeF *ritual_get_22QQuickTableViewPrivate9endExtent(
    QQuickTableViewPrivate *self) {
  return &self->endExtent;
}

//  writes the data member QSizeF QQuickTableViewPrivate::endExtent
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate9endExtent(
    QQuickTableViewPrivate *self,
    const QSizeF *value) {
  self->endExtent = *value;
}

//  reads the data member QRectF QQuickTableViewPrivate::viewportRect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_22QQuickTableViewPrivate12viewportRect(
    QQuickTableViewPrivate *self) {
  return &self->viewportRect;
}

//  writes the data member QRectF QQuickTableViewPrivate::viewportRect
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate12viewportRect(
    QQuickTableViewPrivate *self,
    const QRectF *value) {
  self->viewportRect = *value;
}

//  reads the data member QSize QQuickTableViewPrivate::tableSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_22QQuickTableViewPrivate9tableSize(
    QQuickTableViewPrivate *self) {
  return &self->tableSize;
}

//  writes the data member QSize QQuickTableViewPrivate::tableSize
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate9tableSize(
    QQuickTableViewPrivate *self,
    const QSize *value) {
  self->tableSize = *value;
}

//  reads the data member RebuildState QQuickTableViewPrivate::rebuildState
extern "C" Q_DECL_EXPORT
QQuickTableViewPrivate::RebuildState ritual_get_22QQuickTableViewPrivate12rebuildState(
    QQuickTableViewPrivate *self) {
  return self->rebuildState;
}

//  writes the data member RebuildState QQuickTableViewPrivate::rebuildState
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate12rebuildState(
    QQuickTableViewPrivate *self,
    QQuickTableViewPrivate::RebuildState value) {
  self->rebuildState = value;
}

//  reads the data member RebuildOptions
//      QQuickTableViewPrivate::rebuildOptions
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuickTableViewPrivate14rebuildOptions(
    QQuickTableViewPrivate *self) {
  return static_cast<int>(self->rebuildOptions.toInt());
}

//  writes the data member RebuildOptions
//      QQuickTableViewPrivate::rebuildOptions
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate14rebuildOptions(
    QQuickTableViewPrivate *self,
    int value) {
  self->rebuildOptions = QFlags<QQuickTableViewPrivate::RebuildOption>::fromInt(value);
}

//  reads the data member RebuildOptions
//      QQuickTableViewPrivate::scheduledRebuildOptions
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuickTableViewPrivate23scheduledRebuildOptions(
    QQuickTableViewPrivate *self) {
  return static_cast<int>(self->scheduledRebuildOptions.toInt());
}

//  writes the data member RebuildOptions
//      QQuickTableViewPrivate::scheduledRebuildOptions
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate23scheduledRebuildOptions(
    QQuickTableViewPrivate *self,
    int value) {
  self->scheduledRebuildOptions = QFlags<QQuickTableViewPrivate::RebuildOption>::fromInt(value);
}

//  reads the data member TableEdgeLoadRequest
//      QQuickTableViewPrivate::loadRequest
extern "C" Q_DECL_EXPORT
QQuickTableViewPrivate::TableEdgeLoadRequest *ritual_get_22QQuickTableViewPrivate11loadRequest(
    QQuickTableViewPrivate *self) {
  return &self->loadRequest;
}

//  writes the data member TableEdgeLoadRequest
//      QQuickTableViewPrivate::loadRequest
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate11loadRequest(
    QQuickTableViewPrivate *self,
    const QQuickTableViewPrivate::TableEdgeLoadRequest *value) {
  self->loadRequest = *value;
}

//  reads the data member QSizeF QQuickTableViewPrivate::cellSpacing
extern "C" Q_DECL_EXPORT
QSizeF *ritual_get_22QQuickTableViewPrivate11cellSpacing(
    QQuickTableViewPrivate *self) {
  return &self->cellSpacing;
}

//  writes the data member QSizeF QQuickTableViewPrivate::cellSpacing
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate11cellSpacing(
    QQuickTableViewPrivate *self,
    const QSizeF *value) {
  self->cellSpacing = *value;
}

//  reads the data member bool
//      QQuickTableViewPrivate::blockItemCreatedCallback
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickTableViewPrivate24blockItemCreatedCallback(
    QQuickTableViewPrivate *self) {
  return self->blockItemCreatedCallback;
}

//  writes the data member bool
//      QQuickTableViewPrivate::blockItemCreatedCallback
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate24blockItemCreatedCallback(
    QQuickTableViewPrivate *self,
    bool value) {
  self->blockItemCreatedCallback = value;
}

//  reads the data member bool QQuickTableViewPrivate::layoutWarningIssued
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickTableViewPrivate19layoutWarningIssued(
    QQuickTableViewPrivate *self) {
  return self->layoutWarningIssued;
}

//  writes the data member bool QQuickTableViewPrivate::layoutWarningIssued
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate19layoutWarningIssued(
    QQuickTableViewPrivate *self,
    bool value) {
  self->layoutWarningIssued = value;
}

//  reads the data member bool QQuickTableViewPrivate::polishing
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickTableViewPrivate9polishing(
    QQuickTableViewPrivate *self) {
  return self->polishing;
}

//  writes the data member bool QQuickTableViewPrivate::polishing
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate9polishing(
    QQuickTableViewPrivate *self,
    bool value) {
  self->polishing = value;
}

//  reads the data member bool QQuickTableViewPrivate::syncVertically
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickTableViewPrivate14syncVertically(
    QQuickTableViewPrivate *self) {
  return self->syncVertically;
}

//  writes the data member bool QQuickTableViewPrivate::syncVertically
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate14syncVertically(
    QQuickTableViewPrivate *self,
    bool value) {
  self->syncVertically = value;
}

//  reads the data member bool QQuickTableViewPrivate::syncHorizontally
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickTableViewPrivate16syncHorizontally(
    QQuickTableViewPrivate *self) {
  return self->syncHorizontally;
}

//  writes the data member bool QQuickTableViewPrivate::syncHorizontally
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate16syncHorizontally(
    QQuickTableViewPrivate *self,
    bool value) {
  self->syncHorizontally = value;
}

//  reads the data member bool QQuickTableViewPrivate::inSetLocalViewportPos
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickTableViewPrivate21inSetLocalViewportPos(
    QQuickTableViewPrivate *self) {
  return self->inSetLocalViewportPos;
}

//  writes the data member bool QQuickTableViewPrivate::inSetLocalViewportPos
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate21inSetLocalViewportPos(
    QQuickTableViewPrivate *self,
    bool value) {
  self->inSetLocalViewportPos = value;
}

//  reads the data member bool
//      QQuickTableViewPrivate::inSyncViewportPosRecursive
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickTableViewPrivate26inSyncViewportPosRecursive(
    QQuickTableViewPrivate *self) {
  return self->inSyncViewportPosRecursive;
}

//  writes the data member bool
//      QQuickTableViewPrivate::inSyncViewportPosRecursive
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate26inSyncViewportPosRecursive(
    QQuickTableViewPrivate *self,
    bool value) {
  self->inSyncViewportPosRecursive = value;
}

//  reads the data member bool QQuickTableViewPrivate::inUpdateContentSize
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickTableViewPrivate19inUpdateContentSize(
    QQuickTableViewPrivate *self) {
  return self->inUpdateContentSize;
}

//  writes the data member bool QQuickTableViewPrivate::inUpdateContentSize
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate19inUpdateContentSize(
    QQuickTableViewPrivate *self,
    bool value) {
  self->inUpdateContentSize = value;
}

//  reads the data member bool QQuickTableViewPrivate::animate
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickTableViewPrivate7animate(
    QQuickTableViewPrivate *self) {
  return self->animate;
}

//  writes the data member bool QQuickTableViewPrivate::animate
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate7animate(
    QQuickTableViewPrivate *self,
    bool value) {
  self->animate = value;
}

//  reads the data member bool QQuickTableViewPrivate::keyNavigationEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickTableViewPrivate20keyNavigationEnabled(
    QQuickTableViewPrivate *self) {
  return self->keyNavigationEnabled;
}

//  writes the data member bool QQuickTableViewPrivate::keyNavigationEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate20keyNavigationEnabled(
    QQuickTableViewPrivate *self,
    bool value) {
  self->keyNavigationEnabled = value;
}

//  reads the data member bool
//      QQuickTableViewPrivate::pointerNavigationEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickTableViewPrivate24pointerNavigationEnabled(
    QQuickTableViewPrivate *self) {
  return self->pointerNavigationEnabled;
}

//  writes the data member bool
//      QQuickTableViewPrivate::pointerNavigationEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate24pointerNavigationEnabled(
    QQuickTableViewPrivate *self,
    bool value) {
  self->pointerNavigationEnabled = value;
}

//  reads the data member bool QQuickTableViewPrivate::alternatingRows
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickTableViewPrivate15alternatingRows(
    QQuickTableViewPrivate *self) {
  return self->alternatingRows;
}

//  writes the data member bool QQuickTableViewPrivate::alternatingRows
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate15alternatingRows(
    QQuickTableViewPrivate *self,
    bool value) {
  self->alternatingRows = value;
}

//  reads the data member bool QQuickTableViewPrivate::resizableColumns
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickTableViewPrivate16resizableColumns(
    QQuickTableViewPrivate *self) {
  return self->resizableColumns;
}

//  writes the data member bool QQuickTableViewPrivate::resizableColumns
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate16resizableColumns(
    QQuickTableViewPrivate *self,
    bool value) {
  self->resizableColumns = value;
}

//  reads the data member bool QQuickTableViewPrivate::resizableRows
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickTableViewPrivate13resizableRows(
    QQuickTableViewPrivate *self) {
  return self->resizableRows;
}

//  writes the data member bool QQuickTableViewPrivate::resizableRows
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate13resizableRows(
    QQuickTableViewPrivate *self,
    bool value) {
  self->resizableRows = value;
}

#if QT_CONFIG(cursor)
//  reads the data member bool QQuickTableViewPrivate::m_cursorSet
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickTableViewPrivate11m_cursorSet(
    QQuickTableViewPrivate *self) {
  return self->m_cursorSet;
}
#endif  // QT_CONFIG(cursor)

#if QT_CONFIG(cursor)
//  writes the data member bool QQuickTableViewPrivate::m_cursorSet
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate11m_cursorSet(
    QQuickTableViewPrivate *self,
    bool value) {
  self->m_cursorSet = value;
}
#endif  // QT_CONFIG(cursor)

//  reads the data member bool QQuickTableViewPrivate::isTransposed
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickTableViewPrivate12isTransposed(
    QQuickTableViewPrivate *self) {
  return self->isTransposed;
}

//  writes the data member bool QQuickTableViewPrivate::isTransposed
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate12isTransposed(
    QQuickTableViewPrivate *self,
    bool value) {
  self->isTransposed = value;
}

//  reads the data member bool QQuickTableViewPrivate::warnNoSelectionModel
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickTableViewPrivate20warnNoSelectionModel(
    QQuickTableViewPrivate *self) {
  return self->warnNoSelectionModel;
}

//  writes the data member bool QQuickTableViewPrivate::warnNoSelectionModel
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate20warnNoSelectionModel(
    QQuickTableViewPrivate *self,
    bool value) {
  self->warnNoSelectionModel = value;
}

//  reads the data member QQmlDelegateModel::DelegateModelAccess
//      QQuickTableViewPrivate::assignedDelegateModelAccess
extern "C" Q_DECL_EXPORT
QQmlDelegateModel::DelegateModelAccess ritual_get_22QQuickTableViewPrivate27assignedDelegateModelAccess(
    QQuickTableViewPrivate *self) {
  return self->assignedDelegateModelAccess;
}

//  writes the data member QQmlDelegateModel::DelegateModelAccess
//      QQuickTableViewPrivate::assignedDelegateModelAccess
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate27assignedDelegateModelAccess(
    QQuickTableViewPrivate *self,
    QQmlDelegateModel::DelegateModelAccess value) {
  self->assignedDelegateModelAccess = value;
}

//  reads the data member QJSValue QQuickTableViewPrivate::rowHeightProvider
extern "C" Q_DECL_EXPORT
QJSValue *ritual_get_22QQuickTableViewPrivate17rowHeightProvider(
    QQuickTableViewPrivate *self) {
  return &self->rowHeightProvider;
}

//  writes the data member QJSValue QQuickTableViewPrivate::rowHeightProvider
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate17rowHeightProvider(
    QQuickTableViewPrivate *self,
    const QJSValue *value) {
  self->rowHeightProvider = *value;
}

//  reads the data member QJSValue
//      QQuickTableViewPrivate::columnWidthProvider
extern "C" Q_DECL_EXPORT
QJSValue *ritual_get_22QQuickTableViewPrivate19columnWidthProvider(
    QQuickTableViewPrivate *self) {
  return &self->columnWidthProvider;
}

//  writes the data member QJSValue
//      QQuickTableViewPrivate::columnWidthProvider
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate19columnWidthProvider(
    QQuickTableViewPrivate *self,
    const QJSValue *value) {
  self->columnWidthProvider = *value;
}

//  reads the data member EdgeRange QQuickTableViewPrivate::cachedColumnWidth
extern "C" Q_DECL_EXPORT
QQuickTableViewPrivate::EdgeRange *ritual_get_22QQuickTableViewPrivate17cachedColumnWidth(
    QQuickTableViewPrivate *self) {
  return &self->cachedColumnWidth;
}

//  writes the data member EdgeRange
//      QQuickTableViewPrivate::cachedColumnWidth
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate17cachedColumnWidth(
    QQuickTableViewPrivate *self,
    const QQuickTableViewPrivate::EdgeRange *value) {
  self->cachedColumnWidth = *value;
}

//  reads the data member EdgeRange QQuickTableViewPrivate::cachedRowHeight
extern "C" Q_DECL_EXPORT
QQuickTableViewPrivate::EdgeRange *ritual_get_22QQuickTableViewPrivate15cachedRowHeight(
    QQuickTableViewPrivate *self) {
  return &self->cachedRowHeight;
}

//  writes the data member EdgeRange QQuickTableViewPrivate::cachedRowHeight
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate15cachedRowHeight(
    QQuickTableViewPrivate *self,
    const QQuickTableViewPrivate::EdgeRange *value) {
  self->cachedRowHeight = *value;
}

//  reads the data member QSizeF QQuickTableViewPrivate::averageEdgeSize
extern "C" Q_DECL_EXPORT
QSizeF *ritual_get_22QQuickTableViewPrivate15averageEdgeSize(
    QQuickTableViewPrivate *self) {
  return &self->averageEdgeSize;
}

//  writes the data member QSizeF QQuickTableViewPrivate::averageEdgeSize
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate15averageEdgeSize(
    QQuickTableViewPrivate *self,
    const QSizeF *value) {
  self->averageEdgeSize = *value;
}

//  reads the data member Qt::Orientations
//      QQuickTableViewPrivate::assignedSyncDirection
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuickTableViewPrivate21assignedSyncDirection(
    QQuickTableViewPrivate *self) {
  return static_cast<int>(self->assignedSyncDirection.toInt());
}

//  writes the data member Qt::Orientations
//      QQuickTableViewPrivate::assignedSyncDirection
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate21assignedSyncDirection(
    QQuickTableViewPrivate *self,
    int value) {
  self->assignedSyncDirection = QFlags<Qt::Orientation>::fromInt(value);
}

//  reads the data member QQuickTableView::SelectionBehavior
//      QQuickTableViewPrivate::selectionBehavior
extern "C" Q_DECL_EXPORT
QQuickTableView::SelectionBehavior ritual_get_22QQuickTableViewPrivate17selectionBehavior(
    QQuickTableViewPrivate *self) {
  return self->selectionBehavior;
}

//  writes the data member QQuickTableView::SelectionBehavior
//      QQuickTableViewPrivate::selectionBehavior
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate17selectionBehavior(
    QQuickTableViewPrivate *self,
    QQuickTableView::SelectionBehavior value) {
  self->selectionBehavior = value;
}

//  reads the data member QQuickTableView::SelectionMode
//      QQuickTableViewPrivate::selectionMode
extern "C" Q_DECL_EXPORT
QQuickTableView::SelectionMode ritual_get_22QQuickTableViewPrivate13selectionMode(
    QQuickTableViewPrivate *self) {
  return self->selectionMode;
}

//  writes the data member QQuickTableView::SelectionMode
//      QQuickTableViewPrivate::selectionMode
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate13selectionMode(
    QQuickTableViewPrivate *self,
    QQuickTableView::SelectionMode value) {
  self->selectionMode = value;
}

//  reads the data member QItemSelectionModel::SelectionFlag
//      QQuickTableViewPrivate::selectionFlag
extern "C" Q_DECL_EXPORT
QItemSelectionModel::SelectionFlag ritual_get_22QQuickTableViewPrivate13selectionFlag(
    QQuickTableViewPrivate *self) {
  return self->selectionFlag;
}

//  writes the data member QItemSelectionModel::SelectionFlag
//      QQuickTableViewPrivate::selectionFlag
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate13selectionFlag(
    QQuickTableViewPrivate *self,
    QItemSelectionModel::SelectionFlag value) {
  self->selectionFlag = value;
}

//  reads the data member bool QQuickTableViewPrivate::inSelectionModelUpdate
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickTableViewPrivate22inSelectionModelUpdate(
    QQuickTableViewPrivate *self) {
  return self->inSelectionModelUpdate;
}

//  writes the data member bool
//      QQuickTableViewPrivate::inSelectionModelUpdate
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate22inSelectionModelUpdate(
    QQuickTableViewPrivate *self,
    bool value) {
  self->inSelectionModelUpdate = value;
}

//  reads the data member bool
//      QQuickTableViewPrivate::needsModelSynchronization
extern "C" Q_DECL_EXPORT
bool ritual_get_22QQuickTableViewPrivate25needsModelSynchronization(
    QQuickTableViewPrivate *self) {
  return self->needsModelSynchronization;
}

//  writes the data member bool
//      QQuickTableViewPrivate::needsModelSynchronization
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate25needsModelSynchronization(
    QQuickTableViewPrivate *self,
    bool value) {
  self->needsModelSynchronization = value;
}

//  reads the data member int
//      QQuickTableViewPrivate::assignedPositionViewAtRowAfterRebuild
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuickTableViewPrivate37assignedPositionViewAtRowAfterRebuild(
    QQuickTableViewPrivate *self) {
  return self->assignedPositionViewAtRowAfterRebuild;
}

//  writes the data member int
//      QQuickTableViewPrivate::assignedPositionViewAtRowAfterRebuild
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate37assignedPositionViewAtRowAfterRebuild(
    QQuickTableViewPrivate *self,
    int value) {
  self->assignedPositionViewAtRowAfterRebuild = value;
}

//  reads the data member int
//      QQuickTableViewPrivate::assignedPositionViewAtColumnAfterRebuild
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuickTableViewPrivate40assignedPositionViewAtColumnAfterRebuild(
    QQuickTableViewPrivate *self) {
  return self->assignedPositionViewAtColumnAfterRebuild;
}

//  writes the data member int
//      QQuickTableViewPrivate::assignedPositionViewAtColumnAfterRebuild
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate40assignedPositionViewAtColumnAfterRebuild(
    QQuickTableViewPrivate *self,
    int value) {
  self->assignedPositionViewAtColumnAfterRebuild = value;
}

//  reads the data member int
//      QQuickTableViewPrivate::positionViewAtRowAfterRebuild
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuickTableViewPrivate29positionViewAtRowAfterRebuild(
    QQuickTableViewPrivate *self) {
  return self->positionViewAtRowAfterRebuild;
}

//  writes the data member int
//      QQuickTableViewPrivate::positionViewAtRowAfterRebuild
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate29positionViewAtRowAfterRebuild(
    QQuickTableViewPrivate *self,
    int value) {
  self->positionViewAtRowAfterRebuild = value;
}

//  reads the data member int
//      QQuickTableViewPrivate::positionViewAtColumnAfterRebuild
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuickTableViewPrivate32positionViewAtColumnAfterRebuild(
    QQuickTableViewPrivate *self) {
  return self->positionViewAtColumnAfterRebuild;
}

//  writes the data member int
//      QQuickTableViewPrivate::positionViewAtColumnAfterRebuild
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate32positionViewAtColumnAfterRebuild(
    QQuickTableViewPrivate *self,
    int value) {
  self->positionViewAtColumnAfterRebuild = value;
}

//  reads the data member qreal
//      QQuickTableViewPrivate::positionViewAtRowOffset
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickTableViewPrivate23positionViewAtRowOffset(
    QQuickTableViewPrivate *self) {
  return self->positionViewAtRowOffset;
}

//  writes the data member qreal
//      QQuickTableViewPrivate::positionViewAtRowOffset
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate23positionViewAtRowOffset(
    QQuickTableViewPrivate *self,
    qreal value) {
  self->positionViewAtRowOffset = value;
}

//  reads the data member qreal
//      QQuickTableViewPrivate::positionViewAtColumnOffset
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QQuickTableViewPrivate26positionViewAtColumnOffset(
    QQuickTableViewPrivate *self) {
  return self->positionViewAtColumnOffset;
}

//  writes the data member qreal
//      QQuickTableViewPrivate::positionViewAtColumnOffset
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate26positionViewAtColumnOffset(
    QQuickTableViewPrivate *self,
    qreal value) {
  self->positionViewAtColumnOffset = value;
}

//  reads the data member QRectF
//      QQuickTableViewPrivate::positionViewAtRowSubRect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_22QQuickTableViewPrivate24positionViewAtRowSubRect(
    QQuickTableViewPrivate *self) {
  return &self->positionViewAtRowSubRect;
}

//  writes the data member QRectF
//      QQuickTableViewPrivate::positionViewAtRowSubRect
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate24positionViewAtRowSubRect(
    QQuickTableViewPrivate *self,
    const QRectF *value) {
  self->positionViewAtRowSubRect = *value;
}

//  reads the data member QRectF
//      QQuickTableViewPrivate::positionViewAtColumnSubRect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_22QQuickTableViewPrivate27positionViewAtColumnSubRect(
    QQuickTableViewPrivate *self) {
  return &self->positionViewAtColumnSubRect;
}

//  writes the data member QRectF
//      QQuickTableViewPrivate::positionViewAtColumnSubRect
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate27positionViewAtColumnSubRect(
    QQuickTableViewPrivate *self,
    const QRectF *value) {
  self->positionViewAtColumnSubRect = *value;
}

//  reads the data member Qt::Alignment
//      QQuickTableViewPrivate::positionViewAtRowAlignment
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuickTableViewPrivate26positionViewAtRowAlignment(
    QQuickTableViewPrivate *self) {
  return static_cast<int>(self->positionViewAtRowAlignment.toInt());
}

//  writes the data member Qt::Alignment
//      QQuickTableViewPrivate::positionViewAtRowAlignment
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate26positionViewAtRowAlignment(
    QQuickTableViewPrivate *self,
    int value) {
  self->positionViewAtRowAlignment = QFlags<Qt::AlignmentFlag>::fromInt(value);
}

//  reads the data member Qt::Alignment
//      QQuickTableViewPrivate::positionViewAtColumnAlignment
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuickTableViewPrivate29positionViewAtColumnAlignment(
    QQuickTableViewPrivate *self) {
  return static_cast<int>(self->positionViewAtColumnAlignment.toInt());
}

//  writes the data member Qt::Alignment
//      QQuickTableViewPrivate::positionViewAtColumnAlignment
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate29positionViewAtColumnAlignment(
    QQuickTableViewPrivate *self,
    int value) {
  self->positionViewAtColumnAlignment = QFlags<Qt::AlignmentFlag>::fromInt(value);
}

//  reads the data member QPoint QQuickTableViewPrivate::selectionStartCell
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_22QQuickTableViewPrivate18selectionStartCell(
    QQuickTableViewPrivate *self) {
  return &self->selectionStartCell;
}

//  writes the data member QPoint QQuickTableViewPrivate::selectionStartCell
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate18selectionStartCell(
    QQuickTableViewPrivate *self,
    const QPoint *value) {
  self->selectionStartCell = *value;
}

//  reads the data member QPoint QQuickTableViewPrivate::selectionEndCell
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_22QQuickTableViewPrivate16selectionEndCell(
    QQuickTableViewPrivate *self) {
  return &self->selectionEndCell;
}

//  writes the data member QPoint QQuickTableViewPrivate::selectionEndCell
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate16selectionEndCell(
    QQuickTableViewPrivate *self,
    const QPoint *value) {
  self->selectionEndCell = *value;
}

//  reads the data member QItemSelection
//      QQuickTableViewPrivate::existingSelection
extern "C" Q_DECL_EXPORT
QItemSelection *ritual_get_22QQuickTableViewPrivate17existingSelection(
    QQuickTableViewPrivate *self) {
  return &self->existingSelection;
}

//  writes the data member QItemSelection
//      QQuickTableViewPrivate::existingSelection
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate17existingSelection(
    QQuickTableViewPrivate *self,
    const QItemSelection *value) {
  self->existingSelection = *value;
}

//  reads the data member QMargins QQuickTableViewPrivate::edgesBeforeRebuild
extern "C" Q_DECL_EXPORT
QMargins *ritual_get_22QQuickTableViewPrivate18edgesBeforeRebuild(
    QQuickTableViewPrivate *self) {
  return &self->edgesBeforeRebuild;
}

//  writes the data member QMargins
//      QQuickTableViewPrivate::edgesBeforeRebuild
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate18edgesBeforeRebuild(
    QQuickTableViewPrivate *self,
    const QMargins *value) {
  self->edgesBeforeRebuild = *value;
}

//  reads the data member QSize
//      QQuickTableViewPrivate::tableSizeBeforeRebuild
extern "C" Q_DECL_EXPORT
QSize *ritual_get_22QQuickTableViewPrivate22tableSizeBeforeRebuild(
    QQuickTableViewPrivate *self) {
  return &self->tableSizeBeforeRebuild;
}

//  writes the data member QSize
//      QQuickTableViewPrivate::tableSizeBeforeRebuild
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate22tableSizeBeforeRebuild(
    QQuickTableViewPrivate *self,
    const QSize *value) {
  self->tableSizeBeforeRebuild = *value;
}

//  reads the data member int QQuickTableViewPrivate::currentRow
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuickTableViewPrivate10currentRow(
    QQuickTableViewPrivate *self) {
  return self->currentRow;
}

//  writes the data member int QQuickTableViewPrivate::currentRow
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate10currentRow(
    QQuickTableViewPrivate *self,
    int value) {
  self->currentRow = value;
}

//  reads the data member int QQuickTableViewPrivate::currentColumn
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuickTableViewPrivate13currentColumn(
    QQuickTableViewPrivate *self) {
  return self->currentColumn;
}

//  writes the data member int QQuickTableViewPrivate::currentColumn
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate13currentColumn(
    QQuickTableViewPrivate *self,
    int value) {
  self->currentColumn = value;
}

//  reads the data member QQuickTableViewHoverHandler *
//      QQuickTableViewPrivate::hoverHandler
extern "C" Q_DECL_EXPORT
QQuickTableViewHoverHandler *ritual_get_22QQuickTableViewPrivate12hoverHandler(
    QQuickTableViewPrivate *self) {
  return self->hoverHandler;
}

//  writes the data member QQuickTableViewHoverHandler *
//      QQuickTableViewPrivate::hoverHandler
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate12hoverHandler(
    QQuickTableViewPrivate *self,
    QQuickTableViewHoverHandler *value) {
  self->hoverHandler = value;
}

//  reads the data member QQuickTableViewResizeHandler *
//      QQuickTableViewPrivate::resizeHandler
extern "C" Q_DECL_EXPORT
QQuickTableViewResizeHandler *ritual_get_22QQuickTableViewPrivate13resizeHandler(
    QQuickTableViewPrivate *self) {
  return self->resizeHandler;
}

//  writes the data member QQuickTableViewResizeHandler *
//      QQuickTableViewPrivate::resizeHandler
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate13resizeHandler(
    QQuickTableViewPrivate *self,
    QQuickTableViewResizeHandler *value) {
  self->resizeHandler = value;
}

#if QT_CONFIG(quick_draganddrop)
//  reads the data member QQuickTableViewSectionDragHandler *
//      QQuickTableViewPrivate::sectionDragHandler
extern "C" Q_DECL_EXPORT
QQuickTableViewSectionDragHandler *ritual_get_22QQuickTableViewPrivate18sectionDragHandler(
    QQuickTableViewPrivate *self) {
  return self->sectionDragHandler;
}
#endif  // QT_CONFIG(quick_draganddrop)

#if QT_CONFIG(quick_draganddrop)
//  writes the data member QQuickTableViewSectionDragHandler *
//      QQuickTableViewPrivate::sectionDragHandler
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate18sectionDragHandler(
    QQuickTableViewPrivate *self,
    QQuickTableViewSectionDragHandler *value) {
  self->sectionDragHandler = value;
}
#endif  // QT_CONFIG(quick_draganddrop)

//  reads the data member QQuickTableViewPointerHandler *
//      QQuickTableViewPrivate::activePtrHandler
extern "C" Q_DECL_EXPORT
QQuickTableViewPointerHandler *ritual_get_22QQuickTableViewPrivate16activePtrHandler(
    QQuickTableViewPrivate *self) {
  return self->activePtrHandler;
}

//  writes the data member QQuickTableViewPointerHandler *
//      QQuickTableViewPrivate::activePtrHandler
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate16activePtrHandler(
    QQuickTableViewPrivate *self,
    QQuickTableViewPointerHandler *value) {
  self->activePtrHandler = value;
}

//  reads the data member QQmlTableInstanceModel *
//      QQuickTableViewPrivate::editModel
extern "C" Q_DECL_EXPORT
QQmlTableInstanceModel *ritual_get_22QQuickTableViewPrivate9editModel(
    QQuickTableViewPrivate *self) {
  return self->editModel;
}

//  writes the data member QQmlTableInstanceModel *
//      QQuickTableViewPrivate::editModel
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate9editModel(
    QQuickTableViewPrivate *self,
    QQmlTableInstanceModel *value) {
  self->editModel = value;
}

//  reads the data member QQuickItem * QQuickTableViewPrivate::editItem
extern "C" Q_DECL_EXPORT
QQuickItem *ritual_get_22QQuickTableViewPrivate8editItem(
    QQuickTableViewPrivate *self) {
  return self->editItem;
}

//  writes the data member QQuickItem * QQuickTableViewPrivate::editItem
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate8editItem(
    QQuickTableViewPrivate *self,
    QQuickItem *value) {
  self->editItem = value;
}

//  reads the data member QPersistentModelIndex
//      QQuickTableViewPrivate::editIndex
extern "C" Q_DECL_EXPORT
QPersistentModelIndex *ritual_get_22QQuickTableViewPrivate9editIndex(
    QQuickTableViewPrivate *self) {
  return &self->editIndex;
}

//  writes the data member QPersistentModelIndex
//      QQuickTableViewPrivate::editIndex
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate9editIndex(
    QQuickTableViewPrivate *self,
    const QPersistentModelIndex *value) {
  self->editIndex = *value;
}

//  reads the data member QQuickTableView::EditTriggers
//      QQuickTableViewPrivate::editTriggers
extern "C" Q_DECL_EXPORT
int ritual_get_22QQuickTableViewPrivate12editTriggers(
    QQuickTableViewPrivate *self) {
  return static_cast<int>(self->editTriggers.toInt());
}

//  writes the data member QQuickTableView::EditTriggers
//      QQuickTableViewPrivate::editTriggers
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate12editTriggers(
    QQuickTableViewPrivate *self,
    int value) {
  self->editTriggers = QFlags<QQuickTableView::EditTrigger>::fromInt(value);
}

#if defined(QT_DEBUG)
//  reads the data member QString
//      QQuickTableViewPrivate::forcedIncubationMode
extern "C" Q_DECL_EXPORT
QString *ritual_get_22QQuickTableViewPrivate20forcedIncubationMode(
    QQuickTableViewPrivate *self) {
  return new QString(self->forcedIncubationMode);
}
#endif  // defined(QT_DEBUG)

#if defined(QT_DEBUG)
//  writes the data member QString
//      QQuickTableViewPrivate::forcedIncubationMode
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate20forcedIncubationMode(
    QQuickTableViewPrivate *self,
    const QString *value) {
  self->forcedIncubationMode = *value;
}
#endif  // defined(QT_DEBUG)

//  reads the data member SectionState QQuickTableViewPrivate::m_sectionState
extern "C" Q_DECL_EXPORT
QQuickTableViewPrivate::SectionState ritual_get_22QQuickTableViewPrivate14m_sectionState(
    QQuickTableViewPrivate *self) {
  return self->m_sectionState;
}

//  writes the data member SectionState
//      QQuickTableViewPrivate::m_sectionState
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate14m_sectionState(
    QQuickTableViewPrivate *self,
    QQuickTableViewPrivate::SectionState value) {
  self->m_sectionState = value;
}

#endif  // QT_CONFIG(quick_tableview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(quick_tableview)

//  void QQuickTableViewPrivate::fixup(AxisData &data, qreal minExtent, qreal
//      maxExtent)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN22QQuickTableViewPrivate5fixupERN22QQuickFlickablePrivate8AxisDataEdd(
    QQuickTableViewPrivate *self,
    QQuickFlickablePrivate::AxisData *data,
    qreal minExtent,
    qreal maxExtent) {
  self->QQuickTableViewPrivate::fixup(*data, minExtent, maxExtent);
}

#endif  // QT_CONFIG(quick_tableview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(quick_tableview)

//  reads the data member QQmlTableInstanceModel::ReusableFlag
//      QQuickTableViewPrivate::reusableFlag
extern "C" Q_DECL_EXPORT
QQmlTableInstanceModel::ReusableFlag ritual_get_22QQuickTableViewPrivate12reusableFlag(
    QQuickTableViewPrivate *self) {
  return self->reusableFlag;
}

//  writes the data member QQmlTableInstanceModel::ReusableFlag
//      QQuickTableViewPrivate::reusableFlag
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate12reusableFlag(
    QQuickTableViewPrivate *self,
    QQmlTableInstanceModel::ReusableFlag value) {
  self->reusableFlag = value;
}

#endif  // QT_CONFIG(quick_tableview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(quick_tableview)

//  reads the data member QPointer<QQmlTableInstanceModel>
//      QQuickTableViewPrivate::tableModel
extern "C" Q_DECL_EXPORT
QQmlTableInstanceModel *ritual_get_22QQuickTableViewPrivate10tableModel(
    QQuickTableViewPrivate *self) {
  return (self->tableModel).data();
}

//  writes the data member QPointer<QQmlTableInstanceModel>
//      QQuickTableViewPrivate::tableModel
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate10tableModel(
    QQuickTableViewPrivate *self,
    QQmlTableInstanceModel *value) {
  self->tableModel = QPointer<QQmlTableInstanceModel>(value);
}

//  reads the data member QPointer<QQuickTableView>
//      QQuickTableViewPrivate::assignedSyncView
extern "C" Q_DECL_EXPORT
QQuickTableView *ritual_get_22QQuickTableViewPrivate16assignedSyncView(
    QQuickTableViewPrivate *self) {
  return (self->assignedSyncView).data();
}

//  writes the data member QPointer<QQuickTableView>
//      QQuickTableViewPrivate::assignedSyncView
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate16assignedSyncView(
    QQuickTableViewPrivate *self,
    QQuickTableView *value) {
  self->assignedSyncView = QPointer<QQuickTableView>(value);
}

//  reads the data member QPointer<QQuickTableView>
//      QQuickTableViewPrivate::syncView
extern "C" Q_DECL_EXPORT
QQuickTableView *ritual_get_22QQuickTableViewPrivate8syncView(
    QQuickTableViewPrivate *self) {
  return (self->syncView).data();
}

//  writes the data member QPointer<QQuickTableView>
//      QQuickTableViewPrivate::syncView
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate8syncView(
    QQuickTableViewPrivate *self,
    QQuickTableView *value) {
  self->syncView = QPointer<QQuickTableView>(value);
}

//  reads the data member QPointer<QItemSelectionModel>
//      QQuickTableViewPrivate::selectionModel
extern "C" Q_DECL_EXPORT
QItemSelectionModel *ritual_get_22QQuickTableViewPrivate14selectionModel(
    QQuickTableViewPrivate *self) {
  return (self->selectionModel).data();
}

//  writes the data member QPointer<QItemSelectionModel>
//      QQuickTableViewPrivate::selectionModel
extern "C" Q_DECL_EXPORT
void ritual_set_22QQuickTableViewPrivate14selectionModel(
    QQuickTableViewPrivate *self,
    QItemSelectionModel *value) {
  self->selectionModel = QPointer<QItemSelectionModel>(value);
}

#endif  // QT_CONFIG(quick_tableview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(quick_tableview)

//  the QMetaType of QQuickTableViewPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickTableViewPrivate() {
  return new QMetaType(QMetaType::fromType<QQuickTableViewPrivate>());
}

#endif  // QT_CONFIG(quick_tableview)
