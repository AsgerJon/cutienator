//  Written by dev_tooling.RitualGenerator from the records of
//  QtGraphs/6.12.0/QtGraphs/private/qquickgraphsscatter_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtQuick/qtquickglobal.h>
#include <QtGraphs/qgraphsglobal.h>
#include <QtGraphs/6.12.0/QtGraphs/private/qgraphsglobal_p.h>
#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))
#include <QtGraphs/6.12.0/QtGraphs/private/qgraphsglobal_p.h>
#include <QtGraphs/QtGraphs>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGraphs/6.12.0/QtGraphs/private/qquickgraphsscatter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtGraphs/qscatter3dseries.h>
#include <QtCore/qpoint.h>
#include <QtGui/qvectornd.h>
#include <QtGui/qcolor.h>
#include <QtGraphs/qabstract3dseries.h>
#include <QtCore/qrect.h>
#include <QtQuick/QtQuick>
#include <QtQuick/qquickitem.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtQml/QQmlListProperty>
#include <QtGraphs/QScatter3DSeries>

//  Only a class built on QQuickGraphsScatter may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuickGraphsScatter : QQuickGraphsScatter {
  using QQuickGraphsScatter::calculateSceneScalingFactors;
  using QQuickGraphsScatter::componentComplete;
  using QQuickGraphsScatter::doPicking;
  using QQuickGraphsScatter::doRayPicking;
  using QQuickGraphsScatter::updateShadowQuality;
  using QQuickGraphsScatter::updateLightStrength;
  using QQuickGraphsScatter::startRecordingRemovesAndInserts;
  using QQuickGraphsScatter::getSeriesMultiAxis;
};

//  A QQuickGraphsScatter that Python can take functions over in. Every QQuickGraphsScatter
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickGraphsScatterCall0)(const void *, int *);
typedef void (*CuteQQuickGraphsScatterCall1)(const void *, int, int *);
typedef void (*CuteQQuickGraphsScatterCall2)(const void *, int, bool, int *);
typedef void (*CuteQQuickGraphsScatterCall3)(const void *, QObject *, int *);
typedef void (*CuteQQuickGraphsScatterCall4)(const void *, int *);
typedef void (*CuteQQuickGraphsScatterCall5)(const void *, QAbstract3DAxis *, int *);
typedef void (*CuteQQuickGraphsScatterCall6)(const void *, int *);
typedef void (*CuteQQuickGraphsScatterCall7)(const void *, QAbstract3DAxis *, int *);
typedef void (*CuteQQuickGraphsScatterCall8)(const void *, QAbstract3DAxis *, int *);
typedef void (*CuteQQuickGraphsScatterCall9)(const void *, QAbstract3DAxis *, int *);
typedef void (*CuteQQuickGraphsScatterCall10)(const void *, int *);
typedef void (*CuteQQuickGraphsScatterCall11)(const void *, int *);
typedef bool (*CuteQQuickGraphsScatterCall12)(const void *, const QPointF *, int *);
typedef bool (*CuteQQuickGraphsScatterCall13)(const void *, const QVector3D *, const QVector3D *, int *);
typedef void (*CuteQQuickGraphsScatterCall14)(const void *, int, int *);
typedef void (*CuteQQuickGraphsScatterCall15)(const void *, int *);
typedef void (*CuteQQuickGraphsScatterCall16)(const void *, int *);
typedef void * (*CuteQQuickGraphsScatterCall17)(const void *, QAbstract3DSeries *, int, int *);
typedef void (*CuteQQuickGraphsScatterCall18)(const void *, bool, QObject *, int *);
typedef void (*CuteQQuickGraphsScatterCall19)(const void *, int *);
typedef void (*CuteQQuickGraphsScatterCall20)(const void *, int *);
typedef void (*CuteQQuickGraphsScatterCall21)(const void *, int, int *);
typedef void (*CuteQQuickGraphsScatterCall22)(const void *, QObject *, int *);
typedef void (*CuteQQuickGraphsScatterCall23)(const void *, QObject *, int *);
typedef void (*CuteQQuickGraphsScatterCall24)(const void *, QObject *, int *);
typedef void (*CuteQQuickGraphsScatterCall25)(const void *, QObject *, int *);
typedef void (*CuteQQuickGraphsScatterCall26)(const void *, QObject *, int *);
typedef void (*CuteQQuickGraphsScatterCall27)(const void *, QObject *, int *);
typedef void (*CuteQQuickGraphsScatterCall28)(const void *, QObject *, int *);
typedef void (*CuteQQuickGraphsScatterCall29)(const void *, QObject *, int *);
typedef void (*CuteQQuickGraphsScatterCall30)(const void *, QObject *, int *);
typedef void (*CuteQQuickGraphsScatterCall31)(const void *, QObject *, int *);
typedef void (*CuteQQuickGraphsScatterCall32)(const void *, QObject *, int *);
typedef void (*CuteQQuickGraphsScatterCall33)(const void *, QObject *, int *);
typedef void (*CuteQQuickGraphsScatterCall34)(const void *, QObject *, int *);
typedef void (*CuteQQuickGraphsScatterCall35)(const void *, QObject *, int *);
typedef void (*CuteQQuickGraphsScatterCall36)(const void *, QObject *, int *);
typedef void (*CuteQQuickGraphsScatterCall37)(const void *, QAbstract3DSeries *, int *);
typedef void (*CuteQQuickGraphsScatterCall38)(const void *, QAbstract3DSeries *, int *);
typedef void (*CuteQQuickGraphsScatterCall39)(const void *, QAbstract3DAxis *, int *);
typedef void (*CuteQQuickGraphsScatterCall40)(const void *, QAbstract3DAxis *, int *);
typedef const QList<QAbstract3DAxis *> * (*CuteQQuickGraphsScatterCall41)(const void *, int *);
typedef void (*CuteQQuickGraphsScatterCall42)(const void *, int, int *);
typedef int (*CuteQQuickGraphsScatterCall43)(const void *, int *);
typedef void (*CuteQQuickGraphsScatterCall44)(const void *, int, int *);
typedef int (*CuteQQuickGraphsScatterCall45)(const void *, int *);
typedef int (*CuteQQuickGraphsScatterCall46)(const void *, int *);
typedef void (*CuteQQuickGraphsScatterCall47)(const void *, int, int *);
typedef int (*CuteQQuickGraphsScatterCall48)(const void *, int *);
typedef int (*CuteQQuickGraphsScatterCall49)(const void *, int *);
typedef void (*CuteQQuickGraphsScatterCall50)(const void *, int, int *);
typedef int (*CuteQQuickGraphsScatterCall51)(const void *, int *);
typedef bool (*CuteQQuickGraphsScatterCall52)(const void *, QAbstract3DSeries *, int *);
typedef qsizetype (*CuteQQuickGraphsScatterCall53)(const void *, QCustom3DItem *, int *);
typedef void (*CuteQQuickGraphsScatterCall54)(const void *, int *);
typedef void (*CuteQQuickGraphsScatterCall55)(const void *, QCustom3DItem *, int *);
typedef void (*CuteQQuickGraphsScatterCall56)(const void *, const QVector3D *, int *);
typedef void (*CuteQQuickGraphsScatterCall57)(const void *, QCustom3DItem *, int *);
typedef int (*CuteQQuickGraphsScatterCall58)(const void *, int *);
typedef void * (*CuteQQuickGraphsScatterCall59)(const void *, int *);
typedef qsizetype (*CuteQQuickGraphsScatterCall60)(const void *, int *);
typedef void * (*CuteQQuickGraphsScatterCall61)(const void *, int *);
typedef void (*CuteQQuickGraphsScatterCall62)(const void *, const QRectF *, const QRectF *, int *);
typedef void (*CuteQQuickGraphsScatterCall63)(const void *, int, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickGraphsScatterCall64)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickGraphsScatterCall65)(const void *, int *);
typedef void (*CuteQQuickGraphsScatterCall66)(const void *, int, const QQuickItem::ItemChangeData *, int *);
typedef void (*CuteQQuickGraphsScatterCall67)(const void *, int *);
typedef void (*CuteQQuickGraphsScatterCall68)(const void *, int, int *);
typedef void (*CuteQQuickGraphsScatterCall69)(const void *, int, int *);
typedef void (*CuteQQuickGraphsScatterCall70)(const void *, int, int *);
typedef void (*CuteQQuickGraphsScatterCall71)(const void *, QKeyEvent *, int *);
typedef void (*CuteQQuickGraphsScatterCall72)(const void *, int *);
typedef void (*CuteQQuickGraphsScatterCall73)(const void *, int *);
typedef void (*CuteQQuickGraphsScatterCall74)(const void *, int *);
typedef void (*CuteQQuickGraphsScatterCall75)(const void *, int *);
typedef const QVector3D * (*CuteQQuickGraphsScatterCall76)(const void *, QAbstract3DAxis *, const QVector3D *, int, int *);
typedef float (*CuteQQuickGraphsScatterCall77)(const void *, QAbstract3DAxis *, int, int *);
typedef void (*CuteQQuickGraphsScatterCall78)(const void *, const QString *, const QVector3D *, int *);
typedef void (*CuteQQuickGraphsScatterCall79)(const void *, int *);
typedef void (*CuteQQuickGraphsScatterCall80)(const void *, float, float, int *);
typedef void (*CuteQQuickGraphsScatterCall81)(const void *, bool, int *);
typedef void (*CuteQQuickGraphsScatterCall82)(const void *, int *);
typedef void (*CuteQQuickGraphsScatterCall83)(const void *, QQuick3DRepeater *, const QColor *, int *);
typedef void * (*CuteQQuickGraphsScatterCall84)(const void *, int, int *);
typedef bool (*CuteQQuickGraphsScatterCall85)(const void *, int *);
typedef void * (*CuteQQuickGraphsScatterCall86)(const void *, int *);
typedef void (*CuteQQuickGraphsScatterCall87)(const void *, int *);
typedef void * (*CuteQQuickGraphsScatterCall88)(const void *, QSGNode *, QQuickItem::UpdatePaintNodeData *, int *);
typedef const QRectF * (*CuteQQuickGraphsScatterCall89)(const void *, int *);
typedef const QRectF * (*CuteQQuickGraphsScatterCall90)(const void *, int *);
typedef bool (*CuteQQuickGraphsScatterCall91)(const void *, const QPointF *, int *);
#if QT_CONFIG(im)
typedef const QVariant * (*CuteQQuickGraphsScatterCall92)(const void *, int, int *);
#endif  // QT_CONFIG(im)
typedef void (*CuteQQuickGraphsScatterCall93)(const void *, int *);
typedef void (*CuteQQuickGraphsScatterCall94)(const void *, QKeyEvent *, int *);
#if QT_CONFIG(im)
typedef void (*CuteQQuickGraphsScatterCall95)(const void *, QInputMethodEvent *, int *);
#endif  // QT_CONFIG(im)
typedef void (*CuteQQuickGraphsScatterCall96)(const void *, QFocusEvent *, int *);
typedef void (*CuteQQuickGraphsScatterCall97)(const void *, QFocusEvent *, int *);
typedef void (*CuteQQuickGraphsScatterCall98)(const void *, QMouseEvent *, int *);
typedef void (*CuteQQuickGraphsScatterCall99)(const void *, QMouseEvent *, int *);
typedef void (*CuteQQuickGraphsScatterCall100)(const void *, QMouseEvent *, int *);
typedef void (*CuteQQuickGraphsScatterCall101)(const void *, QMouseEvent *, int *);
typedef void (*CuteQQuickGraphsScatterCall102)(const void *, int *);
typedef void (*CuteQQuickGraphsScatterCall103)(const void *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteQQuickGraphsScatterCall104)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteQQuickGraphsScatterCall105)(const void *, QTouchEvent *, int *);
typedef void (*CuteQQuickGraphsScatterCall106)(const void *, QHoverEvent *, int *);
typedef void (*CuteQQuickGraphsScatterCall107)(const void *, QHoverEvent *, int *);
typedef void (*CuteQQuickGraphsScatterCall108)(const void *, QHoverEvent *, int *);
#if QT_CONFIG(quick_draganddrop)
typedef void (*CuteQQuickGraphsScatterCall109)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
typedef void (*CuteQQuickGraphsScatterCall110)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
typedef void (*CuteQQuickGraphsScatterCall111)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
typedef void (*CuteQQuickGraphsScatterCall112)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(quick_draganddrop)
typedef bool (*CuteQQuickGraphsScatterCall113)(const void *, QQuickItem *, QEvent *, int *);
typedef void (*CuteQQuickGraphsScatterCall114)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickGraphsScatterCall115)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickGraphsScatterCall116)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickGraphsScatterCall117)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickGraphsScatterCall118)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickGraphsScatterCall119)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickGraphsScatterCall120)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickGraphsScatter : public QQuickGraphsScatter {
public:
  using QQuickGraphsScatter::QQuickGraphsScatter;
  void *taken[121] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem14clearSelectionEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem16setSelectionModeE6QFlagsIN10QtGraphs3D13SelectionFlagEE")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem45handleAxisAutoAdjustRangeChangedInOrientationEN15QAbstract3DAxis15AxisOrientationEb")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem30handleAxisRangeChangedBySenderEP7QObject")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem16adjustAxisRangesEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem22handleMultiAxisChangedEP15QAbstract3DAxis")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem25handleLightingModeChangedEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem18handleAxisXChangedEP15QAbstract3DAxis")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem18handleAxisYChangedEP15QAbstract3DAxis")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem18handleAxisZChangedEP15QAbstract3DAxis")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem28calculateSceneScalingFactorsEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem9doPickingE7QPointF")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem12doRayPickingE9QVector3DS0_")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem19updateShadowQualityEN10QtGraphs3D13ShadowQualityE")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem19updateLightStrengthEv")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem31startRecordingRemovesAndInsertsEv")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem18getSeriesMultiAxisEP17QAbstract3DSeriesN15QAbstract3DAxis15AxisOrientationE")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem37handleItemLabelVisibleChangedBySenderEbP7QObject")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem11updateGraphEv")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem9synchDataEv")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem28handleOptimizationHintChangeEN10QtGraphs3D16OptimizationHintE")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem37handleSeriesVisibilityChangedBySenderEP7QObject")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem30handleAxisTitleChangedBySenderEP7QObject")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem31handleAxisLabelsChangedBySenderEP7QObject")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem37handleAxisSegmentCountChangedBySenderEP7QObject")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem40handleAxisSubSegmentCountChangedBySenderEP7QObject")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem36handleAxisLabelFormatChangedBySenderEP7QObject")) {
      taken[27] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem33handleAxisReversedChangedBySenderEP7QObject")) {
      taken[28] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem32handleAxisFormatterDirtyBySenderEP7QObject")) {
      taken[29] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem42handleAxisLabelAutoRotationChangedBySenderEP7QObject")) {
      taken[30] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem43handleAxisScaleLabelsByCountChangedBySenderEP7QObject")) {
      taken[31] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem34handleAxisLabelSizeChangedBySenderEP7QObject")) {
      taken[32] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem40handleAxisTitleVisibilityChangedBySenderEP7QObject")) {
      taken[33] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem40handleAxisLabelVisibilityChangedBySenderEP7QObject")) {
      taken[34] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem35handleAxisTitleFixedChangedBySenderEP7QObject")) {
      taken[35] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem36handleAxisTitleOffsetChangedBySenderEP7QObject")) {
      taken[36] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem17addSeriesInternalEP17QAbstract3DSeries")) {
      taken[37] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem20removeSeriesInternalEP17QAbstract3DSeries")) {
      taken[38] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem7addAxisEP15QAbstract3DAxis")) {
      taken[39] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem11releaseAxisEP15QAbstract3DAxis")) {
      taken[40] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QQuickGraphsItem4axesEv")) {
      taken[41] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem16setRenderingModeEN10QtGraphs3D13RenderingModeE")) {
      taken[42] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QQuickGraphsItem13renderingModeEv")) {
      taken[43] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem24setTransparencyTechniqueEN10QtGraphs3D21TransparencyTechniqueE")) {
      taken[44] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QQuickGraphsItem21transparencyTechniqueEv")) {
      taken[45] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QQuickGraphsItem13selectionModeEv")) {
      taken[46] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem16setShadowQualityEN10QtGraphs3D13ShadowQualityE")) {
      taken[47] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QQuickGraphsItem13shadowQualityEv")) {
      taken[48] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QQuickGraphsItem15selectedElementEv")) {
      taken[49] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem14setMsaaSamplesEi")) {
      taken[50] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QQuickGraphsItem11msaaSamplesEv")) {
      taken[51] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem9hasSeriesEP17QAbstract3DSeries")) {
      taken[52] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem13addCustomItemEP13QCustom3DItem")) {
      taken[53] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem17removeCustomItemsEv")) {
      taken[54] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem16removeCustomItemEP13QCustom3DItem")) {
      taken[55] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem18removeCustomItemAtE9QVector3D")) {
      taken[56] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem17releaseCustomItemEP13QCustom3DItem")) {
      taken[57] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QQuickGraphsItem18selectedLabelIndexEv")) {
      taken[58] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QQuickGraphsItem12selectedAxisEv")) {
      taken[59] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QQuickGraphsItem23selectedCustomItemIndexEv")) {
      taken[60] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QQuickGraphsItem18selectedCustomItemEv")) {
      taken[61] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem14geometryChangeERK6QRectFS2_")) {
      taken[62] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem19updateSelectionModeE6QFlagsIN10QtGraphs3D13SelectionFlagEE")) {
      taken[63] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[64] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem19handleWindowChangedEv")) {
      taken[65] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem10itemChangeENS_10ItemChangeERKNS_14ItemChangeDataE")) {
      taken[66] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem22updateWindowParametersEv")) {
      taken[67] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem25handleSelectionModeChangeE6QFlagsIN10QtGraphs3D13SelectionFlagEE")) {
      taken[68] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem25handleShadowQualityChangeEN10QtGraphs3D13ShadowQualityE")) {
      taken[69] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem27handleSelectedElementChangeEN10QtGraphs3D11ElementTypeE")) {
      taken[70] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem13keyPressEventEP9QKeyEvent")) {
      taken[71] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem21handleThemeTypeChangeEv")) {
      taken[72] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem23handleParentWidthChangeEv")) {
      taken[73] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem24handleParentHeightChangeEv")) {
      taken[74] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem15createSliceViewEv")) {
      taken[75] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem30calculateCategoryLabelPositionEP15QAbstract3DAxis9QVector3Di")) {
      taken[76] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem33calculateCategoryGridLinePositionEP15QAbstract3DAxisi")) {
      taken[77] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem20updateSliceItemLabelERK7QString9QVector3D")) {
      taken[78] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem16toggleSliceGraphEv")) {
      taken[79] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem15updateAxisRangeEff")) {
      taken[80] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem18updateAxisReversedEb")) {
      taken[81] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem26updateSingleHighlightColorEv")) {
      taken[82] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem23handleLabelCountChangedEP16QQuick3DRepeater6QColor")) {
      taken[83] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickGraphsItem17createDefaultAxisEN15QAbstract3DAxis15AxisOrientationE")) {
      taken[84] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QQuickItem17isTextureProviderEv")) {
      taken[85] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QQuickItem15textureProviderEv")) {
      taken[86] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem16releaseResourcesEv")) {
      taken[87] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem15updatePaintNodeEP7QSGNodePNS_19UpdatePaintNodeDataE")) {
      taken[88] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QQuickItem12boundingRectEv")) {
      taken[89] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QQuickItem8clipRectEv")) {
      taken[90] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK10QQuickItem8containsERK7QPointF")) {
      taken[91] = call;
      return true;
    }
#if QT_CONFIG(im)
    if (!std::strcmp(key, "_ZNK10QQuickItem16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[92] = call;
      return true;
    }
#endif  // QT_CONFIG(im)
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[93] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem15keyReleaseEventEP9QKeyEvent")) {
      taken[94] = call;
      return true;
    }
#if QT_CONFIG(im)
    if (!std::strcmp(key, "_ZN10QQuickItem16inputMethodEventEP17QInputMethodEvent")) {
      taken[95] = call;
      return true;
    }
#endif  // QT_CONFIG(im)
    if (!std::strcmp(key, "_ZN10QQuickItem12focusInEventEP11QFocusEvent")) {
      taken[96] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem13focusOutEventEP11QFocusEvent")) {
      taken[97] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem15mousePressEventEP11QMouseEvent")) {
      taken[98] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem14mouseMoveEventEP11QMouseEvent")) {
      taken[99] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem17mouseReleaseEventEP11QMouseEvent")) {
      taken[100] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[101] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem16mouseUngrabEventEv")) {
      taken[102] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem16touchUngrabEventEv")) {
      taken[103] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN10QQuickItem10wheelEventEP11QWheelEvent")) {
      taken[104] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN10QQuickItem10touchEventEP11QTouchEvent")) {
      taken[105] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem15hoverEnterEventEP11QHoverEvent")) {
      taken[106] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem14hoverMoveEventEP11QHoverEvent")) {
      taken[107] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem15hoverLeaveEventEP11QHoverEvent")) {
      taken[108] = call;
      return true;
    }
#if QT_CONFIG(quick_draganddrop)
    if (!std::strcmp(key, "_ZN10QQuickItem14dragEnterEventEP15QDragEnterEvent")) {
      taken[109] = call;
      return true;
    }
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
    if (!std::strcmp(key, "_ZN10QQuickItem13dragMoveEventEP14QDragMoveEvent")) {
      taken[110] = call;
      return true;
    }
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
    if (!std::strcmp(key, "_ZN10QQuickItem14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[111] = call;
      return true;
    }
#endif  // QT_CONFIG(quick_draganddrop)
#if QT_CONFIG(quick_draganddrop)
    if (!std::strcmp(key, "_ZN10QQuickItem9dropEventEP10QDropEvent")) {
      taken[112] = call;
      return true;
    }
#endif  // QT_CONFIG(quick_draganddrop)
    if (!std::strcmp(key, "_ZN10QQuickItem21childMouseEventFilterEPS_P6QEvent")) {
      taken[113] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN10QQuickItem12updatePolishEv")) {
      taken[114] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[115] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[116] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[117] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[118] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[119] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[120] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void QQuickGraphsScatter::clearSelection()
  void clearSelection() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall0 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsScatter::clearSelection();
  }

  //  void QQuickGraphsScatter::setSelectionMode(QtGraphs3D::SelectionFlags
  //      mode)
  void setSelectionMode(QtGraphs3D::SelectionFlags mode) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall1 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall1>(taken[1]);
      cuteCall(this, static_cast<int>(mode.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsScatter::setSelectionMode(mode);
  }

  //  void QQuickGraphsScatter::handleAxisAutoAdjustRangeChangedInOrientati
  //      on(QAbstract3DAxis::AxisOrientation orientation, bool autoAdjust)
  void handleAxisAutoAdjustRangeChangedInOrientation(
      QAbstract3DAxis::AxisOrientation orientation,
      bool autoAdjust) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall2 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall2>(taken[2]);
      cuteCall(this, static_cast<int>(orientation), autoAdjust, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsScatter::handleAxisAutoAdjustRangeChangedInOrientation(orientation, autoAdjust);
  }

  //  void QQuickGraphsScatter::handleAxisRangeChangedBySender(QObject
  //      *sender)
  void handleAxisRangeChangedBySender(QObject *sender) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall3 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall3>(taken[3]);
      cuteCall(this, sender, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsScatter::handleAxisRangeChangedBySender(sender);
  }

  //  void QQuickGraphsScatter::adjustAxisRanges()
  void adjustAxisRanges() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall4 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall4>(taken[4]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsScatter::adjustAxisRanges();
  }

  //  void QQuickGraphsScatter::handleMultiAxisChanged(QAbstract3DAxis
  //      *axis)
  void handleMultiAxisChanged(QAbstract3DAxis *axis) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall5 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall5>(taken[5]);
      cuteCall(this, axis, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsScatter::handleMultiAxisChanged(axis);
  }

  //  void QQuickGraphsScatter::handleLightingModeChanged()
  void handleLightingModeChanged() override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall6 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall6>(taken[6]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsScatter::handleLightingModeChanged();
  }

  //  void QQuickGraphsScatter::handleAxisXChanged(QAbstract3DAxis *axis)
  void handleAxisXChanged(QAbstract3DAxis *axis) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall7 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall7>(taken[7]);
      cuteCall(this, axis, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsScatter::handleAxisXChanged(axis);
  }

  //  void QQuickGraphsScatter::handleAxisYChanged(QAbstract3DAxis *axis)
  void handleAxisYChanged(QAbstract3DAxis *axis) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall8 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall8>(taken[8]);
      cuteCall(this, axis, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsScatter::handleAxisYChanged(axis);
  }

  //  void QQuickGraphsScatter::handleAxisZChanged(QAbstract3DAxis *axis)
  void handleAxisZChanged(QAbstract3DAxis *axis) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall9 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall9>(taken[9]);
      cuteCall(this, axis, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsScatter::handleAxisZChanged(axis);
  }

  //  void QQuickGraphsScatter::calculateSceneScalingFactors()
  void calculateSceneScalingFactors() override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall10 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall10>(taken[10]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsScatter::calculateSceneScalingFactors();
  }

  //  void QQuickGraphsScatter::componentComplete()
  void componentComplete() override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall11 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall11>(taken[11]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsScatter::componentComplete();
  }

  //  bool QQuickGraphsScatter::doPicking(QPointF position)
  bool doPicking(QPointF position) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall12 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall12>(taken[12]);
      bool cuteGiven = cuteCall(this, &position, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickGraphsScatter::doPicking(position);
  }

  //  bool QQuickGraphsScatter::doRayPicking(QVector3D origin, QVector3D
  //      direction)
  bool doRayPicking(QVector3D origin, QVector3D direction) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall13 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall13>(taken[13]);
      bool cuteGiven = cuteCall(this, &origin, &direction, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickGraphsScatter::doRayPicking(origin, direction);
  }

  //  void
  //      QQuickGraphsScatter::updateShadowQuality(QtGraphs3D::ShadowQualit
  //      y quality)
  void updateShadowQuality(QtGraphs3D::ShadowQuality quality) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall14 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall14>(taken[14]);
      cuteCall(this, static_cast<int>(quality), &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsScatter::updateShadowQuality(quality);
  }

  //  void QQuickGraphsScatter::updateLightStrength()
  void updateLightStrength() override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall15 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall15>(taken[15]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsScatter::updateLightStrength();
  }

  //  void QQuickGraphsScatter::startRecordingRemovesAndInserts()
  void startRecordingRemovesAndInserts() override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall16 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall16>(taken[16]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsScatter::startRecordingRemovesAndInserts();
  }

  //  QAbstract3DAxis
  //      *QQuickGraphsScatter::getSeriesMultiAxis(QAbstract3DSeries
  //      *series, QAbstract3DAxis::AxisOrientation orientation)
  QAbstract3DAxis *getSeriesMultiAxis(
      QAbstract3DSeries *series,
      QAbstract3DAxis::AxisOrientation orientation) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall17 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall17>(taken[17]);
      void * cuteGiven = cuteCall(this, series, static_cast<int>(orientation), &cuteHandled);
      if (cuteHandled) return static_cast<QAbstract3DAxis *>(cuteGiven);
    }
    return QQuickGraphsScatter::getSeriesMultiAxis(series, orientation);
  }

  //  void QQuickGraphsScatter::handleItemLabelVisibleChangedBySender(bool
  //      visible, QObject *sender)
  void handleItemLabelVisibleChangedBySender(
      bool visible,
      QObject *sender) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall18 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall18>(taken[18]);
      cuteCall(this, visible, sender, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsScatter::handleItemLabelVisibleChangedBySender(visible, sender);
  }

  //  void QQuickGraphsScatter::updateGraph()
  void updateGraph() override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall19 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall19>(taken[19]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsScatter::updateGraph();
  }

  //  void QQuickGraphsScatter::synchData()
  void synchData() override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall20 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall20>(taken[20]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsScatter::synchData();
  }

  //  void QQuickGraphsScatter::handleOptimizationHintChange(QtGraphs3D::Op
  //      timizationHint hint)
  void handleOptimizationHintChange(
      QtGraphs3D::OptimizationHint hint) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall21 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall21>(taken[21]);
      cuteCall(this, static_cast<int>(hint), &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsScatter::handleOptimizationHintChange(hint);
  }

  //  void
  //      QQuickGraphsScatter::handleSeriesVisibilityChangedBySender(QObjec
  //      t *sender)
  void handleSeriesVisibilityChangedBySender(QObject *sender) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall22 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall22>(taken[22]);
      cuteCall(this, sender, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsScatter::handleSeriesVisibilityChangedBySender(sender);
  }

  //  void QQuickGraphsItem::handleAxisTitleChangedBySender(QObject
  //      *sender)
  void handleAxisTitleChangedBySender(QObject *sender) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall23 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall23>(taken[23]);
      cuteCall(this, sender, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::handleAxisTitleChangedBySender(sender);
  }

  //  void QQuickGraphsItem::handleAxisLabelsChangedBySender(QObject
  //      *sender)
  void handleAxisLabelsChangedBySender(QObject *sender) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall24 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall24>(taken[24]);
      cuteCall(this, sender, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::handleAxisLabelsChangedBySender(sender);
  }

  //  void QQuickGraphsItem::handleAxisSegmentCountChangedBySender(QObject
  //      *sender)
  void handleAxisSegmentCountChangedBySender(QObject *sender) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall25 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall25>(taken[25]);
      cuteCall(this, sender, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::handleAxisSegmentCountChangedBySender(sender);
  }

  //  void
  //      QQuickGraphsItem::handleAxisSubSegmentCountChangedBySender(QObjec
  //      t *sender)
  void handleAxisSubSegmentCountChangedBySender(QObject *sender) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall26 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall26>(taken[26]);
      cuteCall(this, sender, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::handleAxisSubSegmentCountChangedBySender(sender);
  }

  //  void QQuickGraphsItem::handleAxisLabelFormatChangedBySender(QObject
  //      *sender)
  void handleAxisLabelFormatChangedBySender(QObject *sender) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall27 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall27>(taken[27]);
      cuteCall(this, sender, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::handleAxisLabelFormatChangedBySender(sender);
  }

  //  void QQuickGraphsItem::handleAxisReversedChangedBySender(QObject
  //      *sender)
  void handleAxisReversedChangedBySender(QObject *sender) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall28 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall28>(taken[28]);
      cuteCall(this, sender, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::handleAxisReversedChangedBySender(sender);
  }

  //  void QQuickGraphsItem::handleAxisFormatterDirtyBySender(QObject
  //      *sender)
  void handleAxisFormatterDirtyBySender(QObject *sender) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall29 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall29>(taken[29]);
      cuteCall(this, sender, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::handleAxisFormatterDirtyBySender(sender);
  }

  //  void
  //      QQuickGraphsItem::handleAxisLabelAutoRotationChangedBySender(QObj
  //      ect *sender)
  void handleAxisLabelAutoRotationChangedBySender(QObject *sender) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall30 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall30>(taken[30]);
      cuteCall(this, sender, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::handleAxisLabelAutoRotationChangedBySender(sender);
  }

  //  void
  //      QQuickGraphsItem::handleAxisScaleLabelsByCountChangedBySender(QOb
  //      ject *sender)
  void handleAxisScaleLabelsByCountChangedBySender(
      QObject *sender) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall31 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall31>(taken[31]);
      cuteCall(this, sender, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::handleAxisScaleLabelsByCountChangedBySender(sender);
  }

  //  void QQuickGraphsItem::handleAxisLabelSizeChangedBySender(QObject
  //      *sender)
  void handleAxisLabelSizeChangedBySender(QObject *sender) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall32 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall32>(taken[32]);
      cuteCall(this, sender, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::handleAxisLabelSizeChangedBySender(sender);
  }

  //  void
  //      QQuickGraphsItem::handleAxisTitleVisibilityChangedBySender(QObjec
  //      t *sender)
  void handleAxisTitleVisibilityChangedBySender(QObject *sender) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall33 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall33>(taken[33]);
      cuteCall(this, sender, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::handleAxisTitleVisibilityChangedBySender(sender);
  }

  //  void
  //      QQuickGraphsItem::handleAxisLabelVisibilityChangedBySender(QObjec
  //      t *sender)
  void handleAxisLabelVisibilityChangedBySender(QObject *sender) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall34 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall34>(taken[34]);
      cuteCall(this, sender, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::handleAxisLabelVisibilityChangedBySender(sender);
  }

  //  void QQuickGraphsItem::handleAxisTitleFixedChangedBySender(QObject
  //      *sender)
  void handleAxisTitleFixedChangedBySender(QObject *sender) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall35 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall35>(taken[35]);
      cuteCall(this, sender, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::handleAxisTitleFixedChangedBySender(sender);
  }

  //  void QQuickGraphsItem::handleAxisTitleOffsetChangedBySender(QObject
  //      *sender)
  void handleAxisTitleOffsetChangedBySender(QObject *sender) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall36 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall36>(taken[36]);
      cuteCall(this, sender, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::handleAxisTitleOffsetChangedBySender(sender);
  }

  //  void QQuickGraphsItem::addSeriesInternal(QAbstract3DSeries *series)
  void addSeriesInternal(QAbstract3DSeries *series) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall37 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall37>(taken[37]);
      cuteCall(this, series, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::addSeriesInternal(series);
  }

  //  void QQuickGraphsItem::removeSeriesInternal(QAbstract3DSeries
  //      *series)
  void removeSeriesInternal(QAbstract3DSeries *series) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall38 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall38>(taken[38]);
      cuteCall(this, series, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::removeSeriesInternal(series);
  }

  //  void QQuickGraphsItem::addAxis(QAbstract3DAxis *axis)
  void addAxis(QAbstract3DAxis *axis) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall39 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall39>(taken[39]);
      cuteCall(this, axis, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::addAxis(axis);
  }

  //  void QQuickGraphsItem::releaseAxis(QAbstract3DAxis *axis)
  void releaseAxis(QAbstract3DAxis *axis) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall40 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall40>(taken[40]);
      cuteCall(this, axis, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::releaseAxis(axis);
  }

  //  QList<QAbstract3DAxis *> QQuickGraphsItem::axes() const
  QList<QAbstract3DAxis *> axes() const override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall41 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall41>(taken[41]);
      const QList<QAbstract3DAxis *> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQuickGraphsItem::axes();
  }

  //  void QQuickGraphsItem::setRenderingMode(QtGraphs3D::RenderingMode
  //      mode)
  void setRenderingMode(QtGraphs3D::RenderingMode mode) override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall42 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall42>(taken[42]);
      cuteCall(this, static_cast<int>(mode), &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::setRenderingMode(mode);
  }

  //  QtGraphs3D::RenderingMode QQuickGraphsItem::renderingMode() const
  QtGraphs3D::RenderingMode renderingMode() const override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall43 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall43>(taken[43]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QtGraphs3D::RenderingMode>(cuteGiven);
    }
    return QQuickGraphsItem::renderingMode();
  }

  //  void QQuickGraphsItem::setTransparencyTechnique(QtGraphs3D::Transpare
  //      ncyTechnique technique)
  void setTransparencyTechnique(
      QtGraphs3D::TransparencyTechnique technique) override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall44 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall44>(taken[44]);
      cuteCall(this, static_cast<int>(technique), &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::setTransparencyTechnique(technique);
  }

  //  QtGraphs3D::TransparencyTechnique
  //      QQuickGraphsItem::transparencyTechnique() const
  QtGraphs3D::TransparencyTechnique transparencyTechnique() const override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall45 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall45>(taken[45]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QtGraphs3D::TransparencyTechnique>(cuteGiven);
    }
    return QQuickGraphsItem::transparencyTechnique();
  }

  //  QtGraphs3D::SelectionFlags QQuickGraphsItem::selectionMode() const
  QtGraphs3D::SelectionFlags selectionMode() const override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall46 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall46>(taken[46]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<QtGraphs3D::SelectionFlag>::fromInt(cuteGiven);
    }
    return QQuickGraphsItem::selectionMode();
  }

  //  void QQuickGraphsItem::setShadowQuality(QtGraphs3D::ShadowQuality
  //      quality)
  void setShadowQuality(QtGraphs3D::ShadowQuality quality) override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall47 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall47>(taken[47]);
      cuteCall(this, static_cast<int>(quality), &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::setShadowQuality(quality);
  }

  //  QtGraphs3D::ShadowQuality QQuickGraphsItem::shadowQuality() const
  QtGraphs3D::ShadowQuality shadowQuality() const override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall48 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall48>(taken[48]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QtGraphs3D::ShadowQuality>(cuteGiven);
    }
    return QQuickGraphsItem::shadowQuality();
  }

  //  QtGraphs3D::ElementType QQuickGraphsItem::selectedElement() const
  QtGraphs3D::ElementType selectedElement() const override {
    if (taken[49]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall49 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall49>(taken[49]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QtGraphs3D::ElementType>(cuteGiven);
    }
    return QQuickGraphsItem::selectedElement();
  }

  //  void QQuickGraphsItem::setMsaaSamples(int samples)
  void setMsaaSamples(int samples) override {
    if (taken[50]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall50 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall50>(taken[50]);
      cuteCall(this, samples, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::setMsaaSamples(samples);
  }

  //  int QQuickGraphsItem::msaaSamples() const
  int msaaSamples() const override {
    if (taken[51]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall51 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall51>(taken[51]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickGraphsItem::msaaSamples();
  }

  //  bool QQuickGraphsItem::hasSeries(QAbstract3DSeries *series)
  bool hasSeries(QAbstract3DSeries *series) override {
    if (taken[52]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall52 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall52>(taken[52]);
      bool cuteGiven = cuteCall(this, series, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickGraphsItem::hasSeries(series);
  }

  //  qsizetype QQuickGraphsItem::addCustomItem(QCustom3DItem *item)
  qsizetype addCustomItem(QCustom3DItem *item) override {
    if (taken[53]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall53 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall53>(taken[53]);
      qsizetype cuteGiven = cuteCall(this, item, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickGraphsItem::addCustomItem(item);
  }

  //  void QQuickGraphsItem::removeCustomItems()
  void removeCustomItems() override {
    if (taken[54]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall54 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall54>(taken[54]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::removeCustomItems();
  }

  //  void QQuickGraphsItem::removeCustomItem(QCustom3DItem *item)
  void removeCustomItem(QCustom3DItem *item) override {
    if (taken[55]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall55 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall55>(taken[55]);
      cuteCall(this, item, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::removeCustomItem(item);
  }

  //  void QQuickGraphsItem::removeCustomItemAt(QVector3D position)
  void removeCustomItemAt(QVector3D position) override {
    if (taken[56]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall56 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall56>(taken[56]);
      cuteCall(this, &position, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::removeCustomItemAt(position);
  }

  //  void QQuickGraphsItem::releaseCustomItem(QCustom3DItem *item)
  void releaseCustomItem(QCustom3DItem *item) override {
    if (taken[57]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall57 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall57>(taken[57]);
      cuteCall(this, item, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::releaseCustomItem(item);
  }

  //  int QQuickGraphsItem::selectedLabelIndex() const
  int selectedLabelIndex() const override {
    if (taken[58]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall58 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall58>(taken[58]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickGraphsItem::selectedLabelIndex();
  }

  //  QAbstract3DAxis *QQuickGraphsItem::selectedAxis() const
  QAbstract3DAxis *selectedAxis() const override {
    if (taken[59]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall59 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall59>(taken[59]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAbstract3DAxis *>(cuteGiven);
    }
    return QQuickGraphsItem::selectedAxis();
  }

  //  qsizetype QQuickGraphsItem::selectedCustomItemIndex() const
  qsizetype selectedCustomItemIndex() const override {
    if (taken[60]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall60 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall60>(taken[60]);
      qsizetype cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickGraphsItem::selectedCustomItemIndex();
  }

  //  QCustom3DItem *QQuickGraphsItem::selectedCustomItem() const
  QCustom3DItem *selectedCustomItem() const override {
    if (taken[61]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall61 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall61>(taken[61]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QCustom3DItem *>(cuteGiven);
    }
    return QQuickGraphsItem::selectedCustomItem();
  }

  //  void QQuickGraphsItem::geometryChange(const QRectF &newGeometry,
  //      const QRectF &oldGeometry)
  void geometryChange(
      const QRectF &newGeometry,
      const QRectF &oldGeometry) override {
    if (taken[62]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall62 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall62>(taken[62]);
      cuteCall(this, &newGeometry, &oldGeometry, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::geometryChange(newGeometry, oldGeometry);
  }

  //  void QQuickGraphsItem::updateSelectionMode(QtGraphs3D::SelectionFlags
  //      newMode)
  void updateSelectionMode(QtGraphs3D::SelectionFlags newMode) override {
    if (taken[63]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall63 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall63>(taken[63]);
      cuteCall(this, static_cast<int>(newMode.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::updateSelectionMode(newMode);
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QQuickGraphsItem::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[64]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall64 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall64>(taken[64]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickGraphsItem::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  void QQuickGraphsItem::handleWindowChanged()
  void handleWindowChanged() override {
    if (taken[65]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall65 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall65>(taken[65]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::handleWindowChanged();
  }

  //  void QQuickGraphsItem::itemChange(ItemChange change, const
  //      ItemChangeData &value)
  void itemChange(
      QQuickItem::ItemChange change,
      const QQuickItem::ItemChangeData &value) override {
    if (taken[66]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall66 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall66>(taken[66]);
      cuteCall(this, static_cast<int>(change), &value, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::itemChange(change, value);
  }

  //  void QQuickGraphsItem::updateWindowParameters()
  void updateWindowParameters() override {
    if (taken[67]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall67 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall67>(taken[67]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::updateWindowParameters();
  }

  //  void QQuickGraphsItem::handleSelectionModeChange(QtGraphs3D::Selectio
  //      nFlags mode)
  void handleSelectionModeChange(QtGraphs3D::SelectionFlags mode) override {
    if (taken[68]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall68 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall68>(taken[68]);
      cuteCall(this, static_cast<int>(mode.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::handleSelectionModeChange(mode);
  }

  //  void
  //      QQuickGraphsItem::handleShadowQualityChange(QtGraphs3D::ShadowQua
  //      lity quality)
  void handleShadowQualityChange(
      QtGraphs3D::ShadowQuality quality) override {
    if (taken[69]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall69 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall69>(taken[69]);
      cuteCall(this, static_cast<int>(quality), &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::handleShadowQualityChange(quality);
  }

  //  void
  //      QQuickGraphsItem::handleSelectedElementChange(QtGraphs3D::Element
  //      Type type)
  void handleSelectedElementChange(QtGraphs3D::ElementType type) override {
    if (taken[70]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall70 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall70>(taken[70]);
      cuteCall(this, static_cast<int>(type), &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::handleSelectedElementChange(type);
  }

  //  void QQuickGraphsItem::keyPressEvent(QKeyEvent *ev)
  void keyPressEvent(QKeyEvent *ev) override {
    if (taken[71]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall71 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall71>(taken[71]);
      cuteCall(this, ev, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::keyPressEvent(ev);
  }

  //  void QQuickGraphsItem::handleThemeTypeChange()
  void handleThemeTypeChange() override {
    if (taken[72]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall72 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall72>(taken[72]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::handleThemeTypeChange();
  }

  //  void QQuickGraphsItem::handleParentWidthChange()
  void handleParentWidthChange() override {
    if (taken[73]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall73 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall73>(taken[73]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::handleParentWidthChange();
  }

  //  void QQuickGraphsItem::handleParentHeightChange()
  void handleParentHeightChange() override {
    if (taken[74]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall74 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall74>(taken[74]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::handleParentHeightChange();
  }

  //  void QQuickGraphsItem::createSliceView()
  void createSliceView() override {
    if (taken[75]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall75 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall75>(taken[75]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::createSliceView();
  }

  //  QVector3D
  //      QQuickGraphsItem::calculateCategoryLabelPosition(QAbstract3DAxis
  //      *axis, QVector3D labelPosition, int index)
  QVector3D calculateCategoryLabelPosition(
      QAbstract3DAxis *axis,
      QVector3D labelPosition,
      int index) override {
    if (taken[76]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall76 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall76>(taken[76]);
      const QVector3D * cuteGiven = cuteCall(this, axis, &labelPosition, index, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQuickGraphsItem::calculateCategoryLabelPosition(axis, labelPosition, index);
  }

  //  float
  //      QQuickGraphsItem::calculateCategoryGridLinePosition(QAbstract3DAx
  //      is *axis, int index)
  float calculateCategoryGridLinePosition(
      QAbstract3DAxis *axis,
      int index) override {
    if (taken[77]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall77 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall77>(taken[77]);
      float cuteGiven = cuteCall(this, axis, index, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickGraphsItem::calculateCategoryGridLinePosition(axis, index);
  }

  //  void QQuickGraphsItem::updateSliceItemLabel(const QString &label,
  //      QVector3D position)
  void updateSliceItemLabel(
      const QString &label,
      QVector3D position) override {
    if (taken[78]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall78 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall78>(taken[78]);
      cuteCall(this, &label, &position, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::updateSliceItemLabel(label, position);
  }

  //  void QQuickGraphsItem::toggleSliceGraph()
  void toggleSliceGraph() override {
    if (taken[79]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall79 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall79>(taken[79]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::toggleSliceGraph();
  }

  //  void QQuickGraphsItem::updateAxisRange(float min, float max)
  void updateAxisRange(float min, float max) override {
    if (taken[80]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall80 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall80>(taken[80]);
      cuteCall(this, min, max, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::updateAxisRange(min, max);
  }

  //  void QQuickGraphsItem::updateAxisReversed(bool enable)
  void updateAxisReversed(bool enable) override {
    if (taken[81]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall81 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall81>(taken[81]);
      cuteCall(this, enable, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::updateAxisReversed(enable);
  }

  //  void QQuickGraphsItem::updateSingleHighlightColor()
  void updateSingleHighlightColor() override {
    if (taken[82]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall82 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall82>(taken[82]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::updateSingleHighlightColor();
  }

  //  void QQuickGraphsItem::handleLabelCountChanged(QQuick3DRepeater
  //      *repeater, QColor axisLabelColor)
  void handleLabelCountChanged(
      QQuick3DRepeater *repeater,
      QColor axisLabelColor) override {
    if (taken[83]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall83 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall83>(taken[83]);
      cuteCall(this, repeater, &axisLabelColor, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickGraphsItem::handleLabelCountChanged(repeater, axisLabelColor);
  }

  //  QAbstract3DAxis
  //      *QQuickGraphsItem::createDefaultAxis(QAbstract3DAxis::AxisOrienta
  //      tion orientation)
  QAbstract3DAxis *createDefaultAxis(
      QAbstract3DAxis::AxisOrientation orientation) override {
    if (taken[84]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall84 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall84>(taken[84]);
      void * cuteGiven = cuteCall(this, static_cast<int>(orientation), &cuteHandled);
      if (cuteHandled) return static_cast<QAbstract3DAxis *>(cuteGiven);
    }
    return QQuickGraphsItem::createDefaultAxis(orientation);
  }

  //  bool QQuick3DViewport::isTextureProvider() const
  bool isTextureProvider() const override {
    if (taken[85]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall85 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall85>(taken[85]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuick3DViewport::isTextureProvider();
  }

  //  QSGTextureProvider *QQuick3DViewport::textureProvider() const
  QSGTextureProvider *textureProvider() const override {
    if (taken[86]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall86 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall86>(taken[86]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QSGTextureProvider *>(cuteGiven);
    }
    return QQuick3DViewport::textureProvider();
  }

  //  void QQuick3DViewport::releaseResources()
  void releaseResources() override {
    if (taken[87]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall87 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall87>(taken[87]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuick3DViewport::releaseResources();
  }

  //  QSGNode *QQuick3DViewport::updatePaintNode(QSGNode *a0,
  //      UpdatePaintNodeData *a1)
  QSGNode *updatePaintNode(
      QSGNode *a0,
      QQuickItem::UpdatePaintNodeData *a1) override {
    if (taken[88]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall88 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall88>(taken[88]);
      void * cuteGiven = cuteCall(this, a0, a1, &cuteHandled);
      if (cuteHandled) return static_cast<QSGNode *>(cuteGiven);
    }
    return QQuick3DViewport::updatePaintNode(a0, a1);
  }

  //  QRectF QQuickItem::boundingRect() const
  QRectF boundingRect() const override {
    if (taken[89]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall89 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall89>(taken[89]);
      const QRectF * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQuickItem::boundingRect();
  }

  //  QRectF QQuickItem::clipRect() const
  QRectF clipRect() const override {
    if (taken[90]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall90 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall90>(taken[90]);
      const QRectF * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQuickItem::clipRect();
  }

  //  bool QQuickItem::contains(const QPointF &point) const
  bool contains(const QPointF &point) const override {
    if (taken[91]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall91 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall91>(taken[91]);
      bool cuteGiven = cuteCall(this, &point, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickItem::contains(point);
  }

#if QT_CONFIG(im)
  //  QVariant QQuickItem::inputMethodQuery(Qt::InputMethodQuery query)
  //      const
  QVariant inputMethodQuery(Qt::InputMethodQuery query) const override {
    if (taken[92]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall92 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall92>(taken[92]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(query), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QQuickItem::inputMethodQuery(query);
  }
#endif  // QT_CONFIG(im)

  //  void QQuickItem::classBegin()
  void classBegin() override {
    if (taken[93]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall93 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall93>(taken[93]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::classBegin();
  }

  //  void QQuickItem::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[94]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall94 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall94>(taken[94]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::keyReleaseEvent(event);
  }

#if QT_CONFIG(im)
  //  void QQuickItem::inputMethodEvent(QInputMethodEvent *a0)
  void inputMethodEvent(QInputMethodEvent *a0) override {
    if (taken[95]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall95 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall95>(taken[95]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::inputMethodEvent(a0);
  }
#endif  // QT_CONFIG(im)

  //  void QQuickItem::focusInEvent(QFocusEvent *a0)
  void focusInEvent(QFocusEvent *a0) override {
    if (taken[96]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall96 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall96>(taken[96]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::focusInEvent(a0);
  }

  //  void QQuickItem::focusOutEvent(QFocusEvent *a0)
  void focusOutEvent(QFocusEvent *a0) override {
    if (taken[97]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall97 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall97>(taken[97]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::focusOutEvent(a0);
  }

  //  void QQuickItem::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[98]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall98 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall98>(taken[98]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::mousePressEvent(event);
  }

  //  void QQuickItem::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[99]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall99 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall99>(taken[99]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::mouseMoveEvent(event);
  }

  //  void QQuickItem::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[100]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall100 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall100>(taken[100]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::mouseReleaseEvent(event);
  }

  //  void QQuickItem::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[101]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall101 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall101>(taken[101]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::mouseDoubleClickEvent(event);
  }

  //  void QQuickItem::mouseUngrabEvent()
  void mouseUngrabEvent() override {
    if (taken[102]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall102 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall102>(taken[102]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::mouseUngrabEvent();
  }

  //  void QQuickItem::touchUngrabEvent()
  void touchUngrabEvent() override {
    if (taken[103]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall103 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall103>(taken[103]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::touchUngrabEvent();
  }

#if QT_CONFIG(wheelevent)
  //  void QQuickItem::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[104]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall104 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall104>(taken[104]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void QQuickItem::touchEvent(QTouchEvent *event)
  void touchEvent(QTouchEvent *event) override {
    if (taken[105]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall105 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall105>(taken[105]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::touchEvent(event);
  }

  //  void QQuickItem::hoverEnterEvent(QHoverEvent *event)
  void hoverEnterEvent(QHoverEvent *event) override {
    if (taken[106]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall106 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall106>(taken[106]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::hoverEnterEvent(event);
  }

  //  void QQuickItem::hoverMoveEvent(QHoverEvent *event)
  void hoverMoveEvent(QHoverEvent *event) override {
    if (taken[107]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall107 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall107>(taken[107]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::hoverMoveEvent(event);
  }

  //  void QQuickItem::hoverLeaveEvent(QHoverEvent *event)
  void hoverLeaveEvent(QHoverEvent *event) override {
    if (taken[108]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall108 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall108>(taken[108]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::hoverLeaveEvent(event);
  }

#if QT_CONFIG(quick_draganddrop)
  //  void QQuickItem::dragEnterEvent(QDragEnterEvent *a0)
  void dragEnterEvent(QDragEnterEvent *a0) override {
    if (taken[109]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall109 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall109>(taken[109]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::dragEnterEvent(a0);
  }
#endif  // QT_CONFIG(quick_draganddrop)

#if QT_CONFIG(quick_draganddrop)
  //  void QQuickItem::dragMoveEvent(QDragMoveEvent *a0)
  void dragMoveEvent(QDragMoveEvent *a0) override {
    if (taken[110]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall110 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall110>(taken[110]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::dragMoveEvent(a0);
  }
#endif  // QT_CONFIG(quick_draganddrop)

#if QT_CONFIG(quick_draganddrop)
  //  void QQuickItem::dragLeaveEvent(QDragLeaveEvent *a0)
  void dragLeaveEvent(QDragLeaveEvent *a0) override {
    if (taken[111]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall111 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall111>(taken[111]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::dragLeaveEvent(a0);
  }
#endif  // QT_CONFIG(quick_draganddrop)

#if QT_CONFIG(quick_draganddrop)
  //  void QQuickItem::dropEvent(QDropEvent *a0)
  void dropEvent(QDropEvent *a0) override {
    if (taken[112]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall112 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall112>(taken[112]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::dropEvent(a0);
  }
#endif  // QT_CONFIG(quick_draganddrop)

  //  bool QQuickItem::childMouseEventFilter(QQuickItem *a0, QEvent *a1)
  bool childMouseEventFilter(QQuickItem *a0, QEvent *a1) override {
    if (taken[113]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall113 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall113>(taken[113]);
      bool cuteGiven = cuteCall(this, a0, a1, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QQuickItem::childMouseEventFilter(a0, a1);
  }

  //  void QQuickItem::updatePolish()
  void updatePolish() override {
    if (taken[114]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall114 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall114>(taken[114]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QQuickItem::updatePolish();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[115]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall115 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall115>(taken[115]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[116]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall116 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall116>(taken[116]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[117]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall117 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall117>(taken[117]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[118]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall118 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall118>(taken[118]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[119]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall119 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall119>(taken[119]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[120]) {
      int cuteHandled = 0;
      CuteQQuickGraphsScatterCall120 cuteCall = reinterpret_cast<CuteQQuickGraphsScatterCall120>(taken[120]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QQuickGraphsScatter::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return QQuickGraphsScatter::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuickGraphsScatter::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK19QQuickGraphsScatter10metaObjectEv(
    const QQuickGraphsScatter *self) {
  return self->metaObject();
}

//  void *QQuickGraphsScatter::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN19QQuickGraphsScatter11qt_metacastEPKc(
    QQuickGraphsScatter *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickGraphsScatter::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN19QQuickGraphsScatter11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickGraphsScatter *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QQuickGraphsScatter::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN19QQuickGraphsScatter2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QQuickGraphsScatter::tr(s, c, n));
}

//  QQuickGraphsScatter::QQuickGraphsScatter(QQuickItem *parent)
extern "C" Q_DECL_EXPORT
QQuickGraphsScatter *ritual_ZN19QQuickGraphsScatterC1EP10QQuickItem(
    QQuickItem *parent) {
  return new CuteQQuickGraphsScatter(parent);
}

//  QQuickGraphsScatter::~QQuickGraphsScatter()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatterD1Ev(QQuickGraphsScatter *self) {
  delete self;
}

//  void QQuickGraphsScatter::setAxisX(QValue3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter8setAxisXEP12QValue3DAxis(
    QQuickGraphsScatter *self,
    QValue3DAxis *axis) {
  self->setAxisX(axis);
}

//  QValue3DAxis *QQuickGraphsScatter::axisX() const
extern "C" Q_DECL_EXPORT
QValue3DAxis *ritual_ZNK19QQuickGraphsScatter5axisXEv(
    const QQuickGraphsScatter *self) {
  return self->axisX();
}

//  void QQuickGraphsScatter::setAxisY(QValue3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter8setAxisYEP12QValue3DAxis(
    QQuickGraphsScatter *self,
    QValue3DAxis *axis) {
  self->setAxisY(axis);
}

//  QValue3DAxis *QQuickGraphsScatter::axisY() const
extern "C" Q_DECL_EXPORT
QValue3DAxis *ritual_ZNK19QQuickGraphsScatter5axisYEv(
    const QQuickGraphsScatter *self) {
  return self->axisY();
}

//  void QQuickGraphsScatter::setAxisZ(QValue3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter8setAxisZEP12QValue3DAxis(
    QQuickGraphsScatter *self,
    QValue3DAxis *axis) {
  self->setAxisZ(axis);
}

//  QValue3DAxis *QQuickGraphsScatter::axisZ() const
extern "C" Q_DECL_EXPORT
QValue3DAxis *ritual_ZNK19QQuickGraphsScatter5axisZEv(
    const QQuickGraphsScatter *self) {
  return self->axisZ();
}

//  QQmlListProperty<QScatter3DSeries> QQuickGraphsScatter::seriesList()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QScatter3DSeries> *ritual_ZN19QQuickGraphsScatter10seriesListEv(
    QQuickGraphsScatter *self) {
  return new QQmlListProperty<QScatter3DSeries>(self->seriesList());
}

//  void
//      QQuickGraphsScatter::appendSeriesFunc(QQmlListProperty<QScatter3DSeri
//      es> *list, QScatter3DSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter16appendSeriesFuncEP16QQmlListPropertyI16QScatter3DSeriesEPS1_(
    QQmlListProperty<QScatter3DSeries> *list,
    QScatter3DSeries *series) {
  QQuickGraphsScatter::appendSeriesFunc(list, series);
}

//  qsizetype
//      QQuickGraphsScatter::countSeriesFunc(QQmlListProperty<QScatter3DSerie
//      s> *list)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN19QQuickGraphsScatter15countSeriesFuncEP16QQmlListPropertyI16QScatter3DSeriesE(
    QQmlListProperty<QScatter3DSeries> *list) {
  return QQuickGraphsScatter::countSeriesFunc(list);
}

//  QScatter3DSeries
//      *QQuickGraphsScatter::atSeriesFunc(QQmlListProperty<QScatter3DSeries>
//      *list, qsizetype index)
extern "C" Q_DECL_EXPORT
QScatter3DSeries *ritual_ZN19QQuickGraphsScatter12atSeriesFuncEP16QQmlListPropertyI16QScatter3DSeriesEx(
    QQmlListProperty<QScatter3DSeries> *list,
    qsizetype index) {
  return QQuickGraphsScatter::atSeriesFunc(list, index);
}

//  void
//      QQuickGraphsScatter::clearSeriesFunc(QQmlListProperty<QScatter3DSerie
//      s> *list)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter15clearSeriesFuncEP16QQmlListPropertyI16QScatter3DSeriesE(
    QQmlListProperty<QScatter3DSeries> *list) {
  QQuickGraphsScatter::clearSeriesFunc(list);
}

//  void QQuickGraphsScatter::clearSelection()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter14clearSelectionEv(
    QQuickGraphsScatter *self) {
  self->clearSelection();
}

//  void QQuickGraphsScatter::addSeries(QScatter3DSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter9addSeriesEP16QScatter3DSeries(
    QQuickGraphsScatter *self,
    QScatter3DSeries *series) {
  self->addSeries(series);
}

//  void QQuickGraphsScatter::removeSeries(QScatter3DSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter12removeSeriesEP16QScatter3DSeries(
    QQuickGraphsScatter *self,
    QScatter3DSeries *series) {
  self->removeSeries(series);
}

//  QList<QScatter3DSeries *> QQuickGraphsScatter::scatterSeriesList()
extern "C" Q_DECL_EXPORT
QList<QScatter3DSeries *> *ritual_ZN19QQuickGraphsScatter17scatterSeriesListEv(
    QQuickGraphsScatter *self) {
  return new QList<QScatter3DSeries *>(self->scatterSeriesList());
}

//  QScatter3DSeries *QQuickGraphsScatter::selectedSeries() const
extern "C" Q_DECL_EXPORT
QScatter3DSeries *ritual_ZNK19QQuickGraphsScatter14selectedSeriesEv(
    const QQuickGraphsScatter *self) {
  return self->selectedSeries();
}

//  void QQuickGraphsScatter::setSelectedItem(qsizetype index,
//      QScatter3DSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter15setSelectedItemExP16QScatter3DSeries(
    QQuickGraphsScatter *self,
    qsizetype index,
    QScatter3DSeries *series) {
  self->setSelectedItem(index, series);
}

//  qsizetype QQuickGraphsScatter::invalidSelectionIndex()
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN19QQuickGraphsScatter21invalidSelectionIndexEv() {
  return QQuickGraphsScatter::invalidSelectionIndex();
}

//  void QQuickGraphsScatter::setSelectionMode(QtGraphs3D::SelectionFlags
//      mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter16setSelectionModeE6QFlagsIN10QtGraphs3D13SelectionFlagEE(
    QQuickGraphsScatter *self,
    int mode) {
  self->setSelectionMode(QFlags<QtGraphs3D::SelectionFlag>::fromInt(mode));
}

//  bool QQuickGraphsScatter::hasSelectedItemChanged() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QQuickGraphsScatter22hasSelectedItemChangedEv(
    const QQuickGraphsScatter *self) {
  return self->hasSelectedItemChanged();
}

//  void QQuickGraphsScatter::setSelectedItemChanged(bool changed)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter22setSelectedItemChangedEb(
    QQuickGraphsScatter *self,
    bool changed) {
  self->setSelectedItemChanged(changed);
}

//  bool QQuickGraphsScatter::hasItemChanged() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QQuickGraphsScatter14hasItemChangedEv(
    const QQuickGraphsScatter *self) {
  return self->hasItemChanged();
}

//  void QQuickGraphsScatter::setItemChanged(bool changed)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter14setItemChangedEb(
    QQuickGraphsScatter *self,
    bool changed) {
  self->setItemChanged(changed);
}

//  void QQuickGraphsScatter::handleAxisAutoAdjustRangeChangedInOrientation(Q
//      Abstract3DAxis::AxisOrientation orientation, bool autoAdjust)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter45handleAxisAutoAdjustRangeChangedInOrientationEN15QAbstract3DAxis15AxisOrientationEb(
    QQuickGraphsScatter *self,
    QAbstract3DAxis::AxisOrientation orientation,
    bool autoAdjust) {
  self->handleAxisAutoAdjustRangeChangedInOrientation(
      orientation,
      autoAdjust);
}

//  void QQuickGraphsScatter::handleAxisRangeChangedBySender(QObject *sender)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter30handleAxisRangeChangedBySenderEP7QObject(
    QQuickGraphsScatter *self,
    QObject *sender) {
  self->handleAxisRangeChangedBySender(sender);
}

//  void QQuickGraphsScatter::adjustAxisRanges()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter16adjustAxisRangesEv(
    QQuickGraphsScatter *self) {
  self->adjustAxisRanges();
}

//  void QQuickGraphsScatter::handleMultiAxisChanged(QAbstract3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter22handleMultiAxisChangedEP15QAbstract3DAxis(
    QQuickGraphsScatter *self,
    QAbstract3DAxis *axis) {
  self->handleMultiAxisChanged(axis);
}

//  bool QQuickGraphsScatter::hasChangedSeriesList() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QQuickGraphsScatter20hasChangedSeriesListEv(
    const QQuickGraphsScatter *self) {
  return self->hasChangedSeriesList();
}

//  bool QQuickGraphsScatter::isSeriesVisualsDirty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QQuickGraphsScatter20isSeriesVisualsDirtyEv(
    const QQuickGraphsScatter *self) {
  return self->isSeriesVisualsDirty();
}

//  void QQuickGraphsScatter::setSeriesVisualsDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter21setSeriesVisualsDirtyEv(
    QQuickGraphsScatter *self) {
  self->setSeriesVisualsDirty();
}

//  bool QQuickGraphsScatter::isDataDirty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QQuickGraphsScatter11isDataDirtyEv(
    const QQuickGraphsScatter *self) {
  return self->isDataDirty();
}

//  void QQuickGraphsScatter::handleLightingModeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter25handleLightingModeChangedEv(
    QQuickGraphsScatter *self) {
  self->handleLightingModeChanged();
}

//  void QQuickGraphsScatter::handleAxisXChanged(QAbstract3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter18handleAxisXChangedEP15QAbstract3DAxis(
    QQuickGraphsScatter *self,
    QAbstract3DAxis *axis) {
  self->handleAxisXChanged(axis);
}

//  void QQuickGraphsScatter::handleAxisYChanged(QAbstract3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter18handleAxisYChangedEP15QAbstract3DAxis(
    QQuickGraphsScatter *self,
    QAbstract3DAxis *axis) {
  self->handleAxisYChanged(axis);
}

//  void QQuickGraphsScatter::handleAxisZChanged(QAbstract3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter18handleAxisZChangedEP15QAbstract3DAxis(
    QQuickGraphsScatter *self,
    QAbstract3DAxis *axis) {
  self->handleAxisZChanged(axis);
}

//  void QQuickGraphsScatter::handleSeriesMeshChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter23handleSeriesMeshChangedEv(
    QQuickGraphsScatter *self) {
  self->handleSeriesMeshChanged();
}

//  void QQuickGraphsScatter::handleMeshSmoothChanged(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter23handleMeshSmoothChangedEb(
    QQuickGraphsScatter *self,
    bool enable) {
  self->handleMeshSmoothChanged(enable);
}

//  void QQuickGraphsScatter::handleArrayReset()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter16handleArrayResetEv(
    QQuickGraphsScatter *self) {
  self->handleArrayReset();
}

//  void QQuickGraphsScatter::handleItemsAdded(qsizetype startIndex,
//      qsizetype count)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter16handleItemsAddedExx(
    QQuickGraphsScatter *self,
    qsizetype startIndex,
    qsizetype count) {
  self->handleItemsAdded(startIndex, count);
}

//  void QQuickGraphsScatter::handleItemsChanged(qsizetype startIndex,
//      qsizetype count)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter18handleItemsChangedExx(
    QQuickGraphsScatter *self,
    qsizetype startIndex,
    qsizetype count) {
  self->handleItemsChanged(startIndex, count);
}

//  void QQuickGraphsScatter::handleItemsRemoved(qsizetype startIndex,
//      qsizetype count)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter18handleItemsRemovedExx(
    QQuickGraphsScatter *self,
    qsizetype startIndex,
    qsizetype count) {
  self->handleItemsRemoved(startIndex, count);
}

//  void QQuickGraphsScatter::handleItemsInserted(qsizetype startIndex,
//      qsizetype count)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter19handleItemsInsertedExx(
    QQuickGraphsScatter *self,
    qsizetype startIndex,
    qsizetype count) {
  self->handleItemsInserted(startIndex, count);
}

//  void QQuickGraphsScatter::axisXChanged(QValue3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter12axisXChangedEP12QValue3DAxis(
    QQuickGraphsScatter *self,
    QValue3DAxis *axis) {
  self->axisXChanged(axis);
}

//  void QQuickGraphsScatter::axisYChanged(QValue3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter12axisYChangedEP12QValue3DAxis(
    QQuickGraphsScatter *self,
    QValue3DAxis *axis) {
  self->axisYChanged(axis);
}

//  void QQuickGraphsScatter::axisZChanged(QValue3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter12axisZChangedEP12QValue3DAxis(
    QQuickGraphsScatter *self,
    QValue3DAxis *axis) {
  self->axisZChanged(axis);
}

//  void QQuickGraphsScatter::selectedSeriesChanged(QScatter3DSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter21selectedSeriesChangedEP16QScatter3DSeries(
    QQuickGraphsScatter *self,
    QScatter3DSeries *series) {
  self->selectedSeriesChanged(series);
}

//  void QQuickGraphsScatter::calculateSceneScalingFactors()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter28calculateSceneScalingFactorsEv(
    QQuickGraphsScatter *self) {
  self->calculateSceneScalingFactors();
}

//  void QQuickGraphsScatter::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter17componentCompleteEv(
    QQuickGraphsScatter *self) {
  self->componentComplete();
}

//  bool QQuickGraphsScatter::doPicking(QPointF position)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QQuickGraphsScatter9doPickingE7QPointF(
    QQuickGraphsScatter *self,
    const QPointF *position) {
  return self->doPicking(*position);
}

//  bool QQuickGraphsScatter::doRayPicking(QVector3D origin, QVector3D
//      direction)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QQuickGraphsScatter12doRayPickingE9QVector3DS0_(
    QQuickGraphsScatter *self,
    const QVector3D *origin,
    const QVector3D *direction) {
  return self->doRayPicking(*origin, *direction);
}

//  void QQuickGraphsScatter::updateShadowQuality(QtGraphs3D::ShadowQuality
//      quality)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter19updateShadowQualityEN10QtGraphs3D13ShadowQualityE(
    QQuickGraphsScatter *self,
    QtGraphs3D::ShadowQuality quality) {
  self->updateShadowQuality(quality);
}

//  void QQuickGraphsScatter::updateLightStrength()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter19updateLightStrengthEv(
    QQuickGraphsScatter *self) {
  self->updateLightStrength();
}

//  void QQuickGraphsScatter::startRecordingRemovesAndInserts()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter31startRecordingRemovesAndInsertsEv(
    QQuickGraphsScatter *self) {
  self->startRecordingRemovesAndInserts();
}

//  QAbstract3DAxis
//      *QQuickGraphsScatter::getSeriesMultiAxis(QAbstract3DSeries *series,
//      QAbstract3DAxis::AxisOrientation orientation)
extern "C" Q_DECL_EXPORT
QAbstract3DAxis *ritual_ZN19QQuickGraphsScatter18getSeriesMultiAxisEP17QAbstract3DSeriesN15QAbstract3DAxis15AxisOrientationE(
    QQuickGraphsScatter *self,
    QAbstract3DSeries *series,
    QAbstract3DAxis::AxisOrientation orientation) {
  return self->getSeriesMultiAxis(series, orientation);
}

//  void QQuickGraphsScatter::connectSeries(QScatter3DSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter13connectSeriesEP16QScatter3DSeries(
    QQuickGraphsScatter *self,
    QScatter3DSeries *series) {
  self->connectSeries(series);
}

//  void QQuickGraphsScatter::disconnectSeries(QScatter3DSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter16disconnectSeriesEP16QScatter3DSeries(
    QQuickGraphsScatter *self,
    QScatter3DSeries *series) {
  self->disconnectSeries(series);
}

//  qsizetype QQuickGraphsScatter::getItemIndex(QQuick3DModel *item)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN19QQuickGraphsScatter12getItemIndexEP13QQuick3DModel(
    QQuickGraphsScatter *self,
    QQuick3DModel *item) {
  return self->getItemIndex(item);
}

//  QVector3D QQuickGraphsScatter::selectedItemPosition()
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZN19QQuickGraphsScatter20selectedItemPositionEv(
    QQuickGraphsScatter *self) {
  return new QVector3D(self->selectedItemPosition());
}

//  void QQuickGraphsScatter::updateMaterialReference(ScatterModel *model)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter23updateMaterialReferenceEPNS_12ScatterModelE(
    QQuickGraphsScatter *self,
    QQuickGraphsScatter::ScatterModel *model) {
  self->updateMaterialReference(model);
}

//  void QQuickGraphsScatter::updateInstancedMaterialProperties(ScatterModel
//      *graphModel, const bool isHighlight, QQuick3DTexture *seriesTexture,
//      QQuick3DTexture *highlightTexture, const bool transparency)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter33updateInstancedMaterialPropertiesEPNS_12ScatterModelEbP15QQuick3DTextureS3_b(
    QQuickGraphsScatter *self,
    QQuickGraphsScatter::ScatterModel *graphModel,
    bool isHighlight,
    QQuick3DTexture *seriesTexture,
    QQuick3DTexture *highlightTexture,
    bool transparency) {
  self->updateInstancedMaterialProperties(
      graphModel,
      isHighlight,
      seriesTexture,
      highlightTexture,
      transparency);
}

//  void QQuickGraphsScatter::updateItemMaterial(QQuick3DModel *item, bool
//      useGradient, bool rangeGradient, bool usePoint, const QString
//      &materialName)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter18updateItemMaterialEP13QQuick3DModelbbbRK7QString(
    QQuickGraphsScatter *self,
    QQuick3DModel *item,
    bool useGradient,
    bool rangeGradient,
    bool usePoint,
    const QString *materialName) {
  self->updateItemMaterial(
      item,
      useGradient,
      rangeGradient,
      usePoint,
      *materialName);
}

//  void QQuickGraphsScatter::updateMaterialProperties(QQuick3DModel *item,
//      QQuick3DTexture *texture, QColor color, const bool transparency,
//      const bool shaded)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter24updateMaterialPropertiesEP13QQuick3DModelP15QQuick3DTexture6QColorbb(
    QQuickGraphsScatter *self,
    QQuick3DModel *item,
    QQuick3DTexture *texture,
    const QColor *color,
    bool transparency,
    bool shaded) {
  self->updateMaterialProperties(
      item,
      texture,
      *color,
      transparency,
      shaded);
}

//  QQuick3DTexture *QQuickGraphsScatter::createTexture()
extern "C" Q_DECL_EXPORT
QQuick3DTexture *ritual_ZN19QQuickGraphsScatter13createTextureEv(
    QQuickGraphsScatter *self) {
  return self->createTexture();
}

//  QQuick3DNode *QQuickGraphsScatter::createSeriesRoot()
extern "C" Q_DECL_EXPORT
QQuick3DNode *ritual_ZN19QQuickGraphsScatter16createSeriesRootEv(
    QQuickGraphsScatter *self) {
  return self->createSeriesRoot();
}

//  QQuick3DModel *QQuickGraphsScatter::createDataItem(QAbstract3DSeries
//      *series)
extern "C" Q_DECL_EXPORT
QQuick3DModel *ritual_ZN19QQuickGraphsScatter14createDataItemEP17QAbstract3DSeries(
    QQuickGraphsScatter *self,
    QAbstract3DSeries *series) {
  return self->createDataItem(series);
}

//  void QQuickGraphsScatter::removeDataItems(ScatterModel *graphModel,
//      QtGraphs3D::OptimizationHint optimizationHint)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter15removeDataItemsEPNS_12ScatterModelEN10QtGraphs3D16OptimizationHintE(
    QQuickGraphsScatter *self,
    QQuickGraphsScatter::ScatterModel *graphModel,
    QtGraphs3D::OptimizationHint optimizationHint) {
  self->removeDataItems(graphModel, optimizationHint);
}

//  void QQuickGraphsScatter::fixMeshFileName(QString &fileName,
//      QAbstract3DSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter15fixMeshFileNameER7QStringP17QAbstract3DSeries(
    QQuickGraphsScatter *self,
    QString *fileName,
    QAbstract3DSeries *series) {
  self->fixMeshFileName(*fileName, series);
}

//  QString QQuickGraphsScatter::getMeshFileName(QAbstract3DSeries *series)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN19QQuickGraphsScatter15getMeshFileNameEP17QAbstract3DSeries(
    QQuickGraphsScatter *self,
    QAbstract3DSeries *series) {
  return new QString(self->getMeshFileName(series));
}

//  void QQuickGraphsScatter::deleteDataItem(QQuick3DModel *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter14deleteDataItemEP13QQuick3DModel(
    QQuickGraphsScatter *self,
    QQuick3DModel *item) {
  self->deleteDataItem(item);
}

//  void QQuickGraphsScatter::removeDataItems(QList<QQuick3DModel *> &items,
//      qsizetype count)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter15removeDataItemsER5QListIP13QQuick3DModelEx(
    QQuickGraphsScatter *self,
    QList<QQuick3DModel *> *items,
    qsizetype count) {
  self->removeDataItems(*items, count);
}

//  void QQuickGraphsScatter::recreateDataItems()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter17recreateDataItemsEv(
    QQuickGraphsScatter *self) {
  self->recreateDataItems();
}

//  void QQuickGraphsScatter::recreateDataItems(const QList<ScatterModel *>
//      &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter17recreateDataItemsERK5QListIPNS_12ScatterModelEE(
    QQuickGraphsScatter *self,
    const QList<QQuickGraphsScatter::ScatterModel *> *a0) {
  self->recreateDataItems(*a0);
}

//  void QQuickGraphsScatter::addPointsToScatterModel(ScatterModel
//      *graphModel, qsizetype count)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter23addPointsToScatterModelEPNS_12ScatterModelEx(
    QQuickGraphsScatter *self,
    QQuickGraphsScatter::ScatterModel *graphModel,
    qsizetype count) {
  self->addPointsToScatterModel(graphModel, count);
}

//  qsizetype QQuickGraphsScatter::sizeDifference(qsizetype size1, qsizetype
//      size2)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN19QQuickGraphsScatter14sizeDifferenceExx(
    QQuickGraphsScatter *self,
    qsizetype size1,
    qsizetype size2) {
  return self->sizeDifference(size1, size2);
}

//  void QQuickGraphsScatter::handleSeriesChanged(QList<QAbstract3DSeries *>
//      changedSeries)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter19handleSeriesChangedE5QListIP17QAbstract3DSeriesE(
    QQuickGraphsScatter *self,
    const QList<QAbstract3DSeries *> *changedSeries) {
  self->handleSeriesChanged(*changedSeries);
}

//  bool QQuickGraphsScatter::selectedItemInSeries(const QScatter3DSeries
//      *series)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QQuickGraphsScatter20selectedItemInSeriesEPK16QScatter3DSeries(
    QQuickGraphsScatter *self,
    const QScatter3DSeries *series) {
  return self->selectedItemInSeries(series);
}

//  bool QQuickGraphsScatter::isDotPositionInAxisRange(QVector3D dotPos,
//      QScatter3DSeries *series)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QQuickGraphsScatter24isDotPositionInAxisRangeE9QVector3DP16QScatter3DSeries(
    QQuickGraphsScatter *self,
    const QVector3D *dotPos,
    QScatter3DSeries *series) {
  return self->isDotPositionInAxisRange(*dotPos, series);
}

//  float QQuickGraphsScatter::calculatePointScaleSize()
extern "C" Q_DECL_EXPORT
float ritual_ZN19QQuickGraphsScatter23calculatePointScaleSizeEv(
    QQuickGraphsScatter *self) {
  return self->calculatePointScaleSize();
}

//  void QQuickGraphsScatter::updatePointScaleSize()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter20updatePointScaleSizeEv(
    QQuickGraphsScatter *self) {
  self->updatePointScaleSize();
}

//  void QQuickGraphsScatter::calculatePolarXZ(const float posX, const float
//      posZ, float &x, float &z) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK19QQuickGraphsScatter16calculatePolarXZEffRfS0_(
    const QQuickGraphsScatter *self,
    float posX,
    float posZ,
    float *x,
    float *z) {
  self->calculatePolarXZ(posX, posZ, *x, *z);
}

//  void QQuickGraphsScatter::updateSpline(ScatterModel *model)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter12updateSplineEPNS_12ScatterModelE(
    QQuickGraphsScatter *self,
    QQuickGraphsScatter::ScatterModel *model) {
  self->updateSpline(model);
}

//  void QQuickGraphsScatter::createSplineModel(ScatterModel *model)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter17createSplineModelEPNS_12ScatterModelE(
    QQuickGraphsScatter *self,
    QQuickGraphsScatter::ScatterModel *model) {
  self->createSplineModel(model);
}

//  void QQuickGraphsScatter::handleSplineChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter19handleSplineChangedEv(
    QQuickGraphsScatter *self) {
  self->handleSplineChanged();
}

//  void QQuickGraphsScatter::generatePointsForScatterModel(ScatterModel
//      *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter29generatePointsForScatterModelEPNS_12ScatterModelE(
    QQuickGraphsScatter *self,
    QQuickGraphsScatter::ScatterModel *series) {
  self->generatePointsForScatterModel(series);
}

//  void QQuickGraphsScatter::updateScatterGraphItemPositions(ScatterModel
//      *graphModel)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter31updateScatterGraphItemPositionsEPNS_12ScatterModelE(
    QQuickGraphsScatter *self,
    QQuickGraphsScatter::ScatterModel *graphModel) {
  self->updateScatterGraphItemPositions(graphModel);
}

//  void QQuickGraphsScatter::updateScatterGraphItemVisuals(ScatterModel
//      *graphModel)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter29updateScatterGraphItemVisualsEPNS_12ScatterModelE(
    QQuickGraphsScatter *self,
    QQuickGraphsScatter::ScatterModel *graphModel) {
  self->updateScatterGraphItemVisuals(graphModel);
}

//  QQuick3DModel *QQuickGraphsScatter::selected() const
extern "C" Q_DECL_EXPORT
QQuick3DModel *ritual_ZNK19QQuickGraphsScatter8selectedEv(
    const QQuickGraphsScatter *self) {
  return self->selected();
}

//  void QQuickGraphsScatter::setSelected(QQuick3DModel *newSelected)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter11setSelectedEP13QQuick3DModel(
    QQuickGraphsScatter *self,
    QQuick3DModel *newSelected) {
  self->setSelected(newSelected);
}

//  void QQuickGraphsScatter::setSelected(QQuick3DModel *root, qsizetype
//      index)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter11setSelectedEP13QQuick3DModelx(
    QQuickGraphsScatter *self,
    QQuick3DModel *root,
    qsizetype index) {
  self->setSelected(root, index);
}

//  void QQuickGraphsScatter::clearSelectionModel()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter19clearSelectionModelEv(
    QQuickGraphsScatter *self) {
  self->clearSelectionModel();
}

//  void QQuickGraphsScatter::clearAllSelectionInstanced()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter26clearAllSelectionInstancedEv(
    QQuickGraphsScatter *self) {
  self->clearAllSelectionInstanced();
}

//  void QQuickGraphsScatter::handleItemLabelVisibleChangedBySender(bool
//      visible, QObject *sender)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter37handleItemLabelVisibleChangedBySenderEbP7QObject(
    QQuickGraphsScatter *self,
    bool visible,
    QObject *sender) {
  self->handleItemLabelVisibleChangedBySender(visible, sender);
}

//  void
//      QQuickGraphsScatter::optimizationChanged(QtGraphs3D::OptimizationHint
//      toOptimization)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter19optimizationChangedEN10QtGraphs3D16OptimizationHintE(
    QQuickGraphsScatter *self,
    QtGraphs3D::OptimizationHint toOptimization) {
  self->optimizationChanged(toOptimization);
}

//  void QQuickGraphsScatter::updateGraph()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter11updateGraphEv(
    QQuickGraphsScatter *self) {
  self->updateGraph();
}

//  void QQuickGraphsScatter::synchData()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter9synchDataEv(QQuickGraphsScatter *self) {
  self->synchData();
}

//  void QQuickGraphsScatter::handleOptimizationHintChange(QtGraphs3D::Optimi
//      zationHint hint)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter28handleOptimizationHintChangeEN10QtGraphs3D16OptimizationHintE(
    QQuickGraphsScatter *self,
    QtGraphs3D::OptimizationHint hint) {
  self->handleOptimizationHintChange(hint);
}

//  void QQuickGraphsScatter::handleSeriesVisibilityChangedBySender(QObject
//      *sender)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter37handleSeriesVisibilityChangedBySenderEP7QObject(
    QQuickGraphsScatter *self,
    QObject *sender) {
  self->handleSeriesVisibilityChangedBySender(sender);
}

//  bool QQuickGraphsScatter::selectedItemInRange(const ScatterModel
//      *graphModel)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QQuickGraphsScatter19selectedItemInRangeEPKNS_12ScatterModelE(
    QQuickGraphsScatter *self,
    const QQuickGraphsScatter::ScatterModel *graphModel) {
  return self->selectedItemInRange(graphModel);
}

//  ScatterModel *QQuickGraphsScatter::findGraphModel(QScatter3DSeries
//      *series)
extern "C" Q_DECL_EXPORT
QQuickGraphsScatter::ScatterModel *ritual_ZN19QQuickGraphsScatter14findGraphModelEP16QScatter3DSeries(
    QQuickGraphsScatter *self,
    QScatter3DSeries *series) {
  return self->findGraphModel(series);
}

//  void QQuickGraphsScatter::cameraRotationChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQuickGraphsScatter21cameraRotationChangedEv(
    QQuickGraphsScatter *self) {
  self->cameraRotationChanged();
}

//  a Python function taken by a CuteQQuickGraphsScatter, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickGraphsScatter(
    QQuickGraphsScatter *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickGraphsScatter *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickGraphsScatter, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickGraphsScatter() {
  return &QQuickGraphsScatter::staticMetaObject;
}

//  void QQuickGraphsScatter::clearSelection()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QQuickGraphsScatter14clearSelectionEv(
    QQuickGraphsScatter *self) {
  self->QQuickGraphsScatter::clearSelection();
}

//  void QQuickGraphsScatter::setSelectionMode(QtGraphs3D::SelectionFlags
//      mode)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QQuickGraphsScatter16setSelectionModeE6QFlagsIN10QtGraphs3D13SelectionFlagEE(
    QQuickGraphsScatter *self,
    int mode) {
  self->QQuickGraphsScatter::setSelectionMode(
      QFlags<QtGraphs3D::SelectionFlag>::fromInt(mode));
}

//  void QQuickGraphsScatter::handleAxisAutoAdjustRangeChangedInOrientation(Q
//      Abstract3DAxis::AxisOrientation orientation, bool autoAdjust)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QQuickGraphsScatter45handleAxisAutoAdjustRangeChangedInOrientationEN15QAbstract3DAxis15AxisOrientationEb(
    QQuickGraphsScatter *self,
    QAbstract3DAxis::AxisOrientation orientation,
    bool autoAdjust) {
  self->QQuickGraphsScatter::handleAxisAutoAdjustRangeChangedInOrientation(
      orientation,
      autoAdjust);
}

//  void QQuickGraphsScatter::handleAxisRangeChangedBySender(QObject *sender)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QQuickGraphsScatter30handleAxisRangeChangedBySenderEP7QObject(
    QQuickGraphsScatter *self,
    QObject *sender) {
  self->QQuickGraphsScatter::handleAxisRangeChangedBySender(sender);
}

//  void QQuickGraphsScatter::adjustAxisRanges()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QQuickGraphsScatter16adjustAxisRangesEv(
    QQuickGraphsScatter *self) {
  self->QQuickGraphsScatter::adjustAxisRanges();
}

//  void QQuickGraphsScatter::handleMultiAxisChanged(QAbstract3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QQuickGraphsScatter22handleMultiAxisChangedEP15QAbstract3DAxis(
    QQuickGraphsScatter *self,
    QAbstract3DAxis *axis) {
  self->QQuickGraphsScatter::handleMultiAxisChanged(axis);
}

//  void QQuickGraphsScatter::handleLightingModeChanged()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QQuickGraphsScatter25handleLightingModeChangedEv(
    QQuickGraphsScatter *self) {
  self->QQuickGraphsScatter::handleLightingModeChanged();
}

//  void QQuickGraphsScatter::handleAxisXChanged(QAbstract3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QQuickGraphsScatter18handleAxisXChangedEP15QAbstract3DAxis(
    QQuickGraphsScatter *self,
    QAbstract3DAxis *axis) {
  self->QQuickGraphsScatter::handleAxisXChanged(axis);
}

//  void QQuickGraphsScatter::handleAxisYChanged(QAbstract3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QQuickGraphsScatter18handleAxisYChangedEP15QAbstract3DAxis(
    QQuickGraphsScatter *self,
    QAbstract3DAxis *axis) {
  self->QQuickGraphsScatter::handleAxisYChanged(axis);
}

//  void QQuickGraphsScatter::handleAxisZChanged(QAbstract3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QQuickGraphsScatter18handleAxisZChangedEP15QAbstract3DAxis(
    QQuickGraphsScatter *self,
    QAbstract3DAxis *axis) {
  self->QQuickGraphsScatter::handleAxisZChanged(axis);
}

//  void QQuickGraphsScatter::calculateSceneScalingFactors()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QQuickGraphsScatter28calculateSceneScalingFactorsEv(
    QQuickGraphsScatter *self) {
  static_cast<OwnQQuickGraphsScatter *>(self)->OwnQQuickGraphsScatter::calculateSceneScalingFactors();
}

//  void QQuickGraphsScatter::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QQuickGraphsScatter17componentCompleteEv(
    QQuickGraphsScatter *self) {
  static_cast<OwnQQuickGraphsScatter *>(self)->OwnQQuickGraphsScatter::componentComplete();
}

//  bool QQuickGraphsScatter::doPicking(QPointF position)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN19QQuickGraphsScatter9doPickingE7QPointF(
    QQuickGraphsScatter *self,
    const QPointF *position) {
  return static_cast<OwnQQuickGraphsScatter *>(self)->OwnQQuickGraphsScatter::doPicking(
      *position);
}

//  bool QQuickGraphsScatter::doRayPicking(QVector3D origin, QVector3D
//      direction)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN19QQuickGraphsScatter12doRayPickingE9QVector3DS0_(
    QQuickGraphsScatter *self,
    const QVector3D *origin,
    const QVector3D *direction) {
  return static_cast<OwnQQuickGraphsScatter *>(self)->OwnQQuickGraphsScatter::doRayPicking(
      *origin,
      *direction);
}

//  void QQuickGraphsScatter::updateShadowQuality(QtGraphs3D::ShadowQuality
//      quality)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QQuickGraphsScatter19updateShadowQualityEN10QtGraphs3D13ShadowQualityE(
    QQuickGraphsScatter *self,
    QtGraphs3D::ShadowQuality quality) {
  static_cast<OwnQQuickGraphsScatter *>(self)->OwnQQuickGraphsScatter::updateShadowQuality(
      quality);
}

//  void QQuickGraphsScatter::updateLightStrength()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QQuickGraphsScatter19updateLightStrengthEv(
    QQuickGraphsScatter *self) {
  static_cast<OwnQQuickGraphsScatter *>(self)->OwnQQuickGraphsScatter::updateLightStrength();
}

//  void QQuickGraphsScatter::startRecordingRemovesAndInserts()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QQuickGraphsScatter31startRecordingRemovesAndInsertsEv(
    QQuickGraphsScatter *self) {
  static_cast<OwnQQuickGraphsScatter *>(self)->OwnQQuickGraphsScatter::startRecordingRemovesAndInserts();
}

//  QAbstract3DAxis
//      *QQuickGraphsScatter::getSeriesMultiAxis(QAbstract3DSeries *series,
//      QAbstract3DAxis::AxisOrientation orientation)
extern "C" Q_DECL_EXPORT
QAbstract3DAxis *ritual_own_ZN19QQuickGraphsScatter18getSeriesMultiAxisEP17QAbstract3DSeriesN15QAbstract3DAxis15AxisOrientationE(
    QQuickGraphsScatter *self,
    QAbstract3DSeries *series,
    QAbstract3DAxis::AxisOrientation orientation) {
  return static_cast<OwnQQuickGraphsScatter *>(self)->OwnQQuickGraphsScatter::getSeriesMultiAxis(
      series,
      orientation);
}

//  void QQuickGraphsScatter::handleItemLabelVisibleChangedBySender(bool
//      visible, QObject *sender)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QQuickGraphsScatter37handleItemLabelVisibleChangedBySenderEbP7QObject(
    QQuickGraphsScatter *self,
    bool visible,
    QObject *sender) {
  self->QQuickGraphsScatter::handleItemLabelVisibleChangedBySender(
      visible,
      sender);
}

//  void QQuickGraphsScatter::updateGraph()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QQuickGraphsScatter11updateGraphEv(
    QQuickGraphsScatter *self) {
  self->QQuickGraphsScatter::updateGraph();
}

//  void QQuickGraphsScatter::synchData()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QQuickGraphsScatter9synchDataEv(
    QQuickGraphsScatter *self) {
  self->QQuickGraphsScatter::synchData();
}

//  void QQuickGraphsScatter::handleOptimizationHintChange(QtGraphs3D::Optimi
//      zationHint hint)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QQuickGraphsScatter28handleOptimizationHintChangeEN10QtGraphs3D16OptimizationHintE(
    QQuickGraphsScatter *self,
    QtGraphs3D::OptimizationHint hint) {
  self->QQuickGraphsScatter::handleOptimizationHintChange(hint);
}

//  void QQuickGraphsScatter::handleSeriesVisibilityChangedBySender(QObject
//      *sender)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QQuickGraphsScatter37handleSeriesVisibilityChangedBySenderEP7QObject(
    QQuickGraphsScatter *self,
    QObject *sender) {
  self->QQuickGraphsScatter::handleSeriesVisibilityChangedBySender(sender);
}

//  a QQmlListProperty<QScatter3DSeries> a ritual of QQuickGraphsScatter gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQuickGraphsScatter__QQmlListProperty_QScatter3DSeries(
    QQmlListProperty<QScatter3DSeries> *self) {
  delete self;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))

//  reads the data member Scatter3DChangeBitField
//      QQuickGraphsScatter::m_changeTracker
extern "C" Q_DECL_EXPORT
Scatter3DChangeBitField *ritual_get_19QQuickGraphsScatter15m_changeTracker(
    QQuickGraphsScatter *self) {
  return &self->m_changeTracker;
}

//  writes the data member Scatter3DChangeBitField
//      QQuickGraphsScatter::m_changeTracker
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsScatter15m_changeTracker(
    QQuickGraphsScatter *self,
    const Scatter3DChangeBitField *value) {
  self->m_changeTracker = *value;
}

//  reads the data member QList<ChangeItem>
//      QQuickGraphsScatter::m_changedItems
extern "C" Q_DECL_EXPORT
QList<QQuickGraphsScatter::ChangeItem> *ritual_get_19QQuickGraphsScatter14m_changedItems(
    QQuickGraphsScatter *self) {
  return &self->m_changedItems;
}

//  writes the data member QList<ChangeItem>
//      QQuickGraphsScatter::m_changedItems
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsScatter14m_changedItems(
    QQuickGraphsScatter *self,
    const QList<QQuickGraphsScatter::ChangeItem> *value) {
  self->m_changedItems = *value;
}

//  reads the data member bool QQuickGraphsScatter::m_recordInsertsAndRemoves
extern "C" Q_DECL_EXPORT
bool ritual_get_19QQuickGraphsScatter25m_recordInsertsAndRemoves(
    QQuickGraphsScatter *self) {
  return self->m_recordInsertsAndRemoves;
}

//  writes the data member bool
//      QQuickGraphsScatter::m_recordInsertsAndRemoves
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsScatter25m_recordInsertsAndRemoves(
    QQuickGraphsScatter *self,
    bool value) {
  self->m_recordInsertsAndRemoves = value;
}

//  reads the data member float QQuickGraphsScatter::m_maxItemSize
extern "C" Q_DECL_EXPORT
float ritual_get_19QQuickGraphsScatter13m_maxItemSize(
    QQuickGraphsScatter *self) {
  return self->m_maxItemSize;
}

//  writes the data member float QQuickGraphsScatter::m_maxItemSize
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsScatter13m_maxItemSize(
    QQuickGraphsScatter *self,
    float value) {
  self->m_maxItemSize = value;
}

//  reads the data member const float QQuickGraphsScatter::m_defaultMinSize
extern "C" Q_DECL_EXPORT
float ritual_get_19QQuickGraphsScatter16m_defaultMinSize(
    QQuickGraphsScatter *self) {
  return self->m_defaultMinSize;
}

//  reads the data member const float QQuickGraphsScatter::m_defaultMaxSize
extern "C" Q_DECL_EXPORT
float ritual_get_19QQuickGraphsScatter16m_defaultMaxSize(
    QQuickGraphsScatter *self) {
  return self->m_defaultMaxSize;
}

//  reads the data member const float QQuickGraphsScatter::m_itemScaler
extern "C" Q_DECL_EXPORT
float ritual_get_19QQuickGraphsScatter12m_itemScaler(
    QQuickGraphsScatter *self) {
  return self->m_itemScaler;
}

//  reads the data member float QQuickGraphsScatter::m_pointScale
extern "C" Q_DECL_EXPORT
float ritual_get_19QQuickGraphsScatter12m_pointScale(
    QQuickGraphsScatter *self) {
  return self->m_pointScale;
}

//  writes the data member float QQuickGraphsScatter::m_pointScale
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsScatter12m_pointScale(
    QQuickGraphsScatter *self,
    float value) {
  self->m_pointScale = value;
}

//  reads the data member const float
//      QQuickGraphsScatter::m_indicatorScaleAdjustment
extern "C" Q_DECL_EXPORT
float ritual_get_19QQuickGraphsScatter26m_indicatorScaleAdjustment(
    QQuickGraphsScatter *self) {
  return self->m_indicatorScaleAdjustment;
}

//  reads the data member const float
//      QQuickGraphsScatter::m_rangeGradientYHelper
extern "C" Q_DECL_EXPORT
float ritual_get_19QQuickGraphsScatter22m_rangeGradientYHelper(
    QQuickGraphsScatter *self) {
  return self->m_rangeGradientYHelper;
}

//  reads the data member bool QQuickGraphsScatter::m_polarGraph
extern "C" Q_DECL_EXPORT
bool ritual_get_19QQuickGraphsScatter12m_polarGraph(
    QQuickGraphsScatter *self) {
  return self->m_polarGraph;
}

//  writes the data member bool QQuickGraphsScatter::m_polarGraph
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsScatter12m_polarGraph(
    QQuickGraphsScatter *self,
    bool value) {
  self->m_polarGraph = value;
}

//  reads the data member float QQuickGraphsScatter::m_selectedGradientPos
extern "C" Q_DECL_EXPORT
float ritual_get_19QQuickGraphsScatter21m_selectedGradientPos(
    QQuickGraphsScatter *self) {
  return self->m_selectedGradientPos;
}

//  writes the data member float QQuickGraphsScatter::m_selectedGradientPos
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsScatter21m_selectedGradientPos(
    QQuickGraphsScatter *self,
    float value) {
  self->m_selectedGradientPos = value;
}

//  reads the data member qsizetype QQuickGraphsScatter::m_selectedItem
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_19QQuickGraphsScatter14m_selectedItem(
    QQuickGraphsScatter *self) {
  return self->m_selectedItem;
}

//  writes the data member qsizetype QQuickGraphsScatter::m_selectedItem
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsScatter14m_selectedItem(
    QQuickGraphsScatter *self,
    qsizetype value) {
  self->m_selectedItem = value;
}

//  reads the data member QScatter3DSeries *
//      QQuickGraphsScatter::m_selectedItemSeries
extern "C" Q_DECL_EXPORT
QScatter3DSeries *ritual_get_19QQuickGraphsScatter20m_selectedItemSeries(
    QQuickGraphsScatter *self) {
  return self->m_selectedItemSeries;
}

//  writes the data member QScatter3DSeries *
//      QQuickGraphsScatter::m_selectedItemSeries
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsScatter20m_selectedItemSeries(
    QQuickGraphsScatter *self,
    QScatter3DSeries *value) {
  self->m_selectedItemSeries = value;
}

//  reads the data member QQuick3DModel * QQuickGraphsScatter::m_selected
extern "C" Q_DECL_EXPORT
QQuick3DModel *ritual_get_19QQuickGraphsScatter10m_selected(
    QQuickGraphsScatter *self) {
  return self->m_selected;
}

//  writes the data member QQuick3DModel * QQuickGraphsScatter::m_selected
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsScatter10m_selected(
    QQuickGraphsScatter *self,
    QQuick3DModel *value) {
  self->m_selected = value;
}

//  reads the data member QQuick3DModel *
//      QQuickGraphsScatter::m_previousSelected
extern "C" Q_DECL_EXPORT
QQuick3DModel *ritual_get_19QQuickGraphsScatter18m_previousSelected(
    QQuickGraphsScatter *self) {
  return self->m_previousSelected;
}

//  writes the data member QQuick3DModel *
//      QQuickGraphsScatter::m_previousSelected
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsScatter18m_previousSelected(
    QQuickGraphsScatter *self,
    QQuick3DModel *value) {
  self->m_previousSelected = value;
}

//  reads the data member bool QQuickGraphsScatter::m_optimizationChanged
extern "C" Q_DECL_EXPORT
bool ritual_get_19QQuickGraphsScatter21m_optimizationChanged(
    QQuickGraphsScatter *self) {
  return self->m_optimizationChanged;
}

//  writes the data member bool QQuickGraphsScatter::m_optimizationChanged
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsScatter21m_optimizationChanged(
    QQuickGraphsScatter *self,
    bool value) {
  self->m_optimizationChanged = value;
}

//  reads the data member float QQuickGraphsScatter::m_dotSizedScale
extern "C" Q_DECL_EXPORT
float ritual_get_19QQuickGraphsScatter15m_dotSizedScale(
    QQuickGraphsScatter *self) {
  return self->m_dotSizedScale;
}

//  writes the data member float QQuickGraphsScatter::m_dotSizedScale
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsScatter15m_dotSizedScale(
    QQuickGraphsScatter *self,
    float value) {
  self->m_dotSizedScale = value;
}

//  reads the data member QColor QQuickGraphsScatter::m_selectedSeriesColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_19QQuickGraphsScatter21m_selectedSeriesColor(
    QQuickGraphsScatter *self) {
  return &self->m_selectedSeriesColor;
}

//  writes the data member QColor QQuickGraphsScatter::m_selectedSeriesColor
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsScatter21m_selectedSeriesColor(
    QQuickGraphsScatter *self,
    const QColor *value) {
  self->m_selectedSeriesColor = *value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))

//  reads the data member QList<InsertRemoveRecord>
//      QQuickGraphsScatter::m_insertRemoveRecords
extern "C" Q_DECL_EXPORT
QList<QQuickGraphsScatter::InsertRemoveRecord> *ritual_get_19QQuickGraphsScatter21m_insertRemoveRecords(
    QQuickGraphsScatter *self) {
  return &self->m_insertRemoveRecords;
}

//  writes the data member QList<InsertRemoveRecord>
//      QQuickGraphsScatter::m_insertRemoveRecords
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsScatter21m_insertRemoveRecords(
    QQuickGraphsScatter *self,
    const QList<QQuickGraphsScatter::InsertRemoveRecord> *value) {
  self->m_insertRemoveRecords = *value;
}

//  reads the data member QList<ScatterModel *>
//      QQuickGraphsScatter::m_scatterGraphs
extern "C" Q_DECL_EXPORT
QList<QQuickGraphsScatter::ScatterModel *> *ritual_get_19QQuickGraphsScatter15m_scatterGraphs(
    QQuickGraphsScatter *self) {
  return &self->m_scatterGraphs;
}

//  writes the data member QList<ScatterModel *>
//      QQuickGraphsScatter::m_scatterGraphs
extern "C" Q_DECL_EXPORT
void ritual_set_19QQuickGraphsScatter15m_scatterGraphs(
    QQuickGraphsScatter *self,
    const QList<QQuickGraphsScatter::ScatterModel *> *value) {
  self->m_scatterGraphs = *value;
}

#endif  // (QT_CONFIG(graphs_3d)) && (!(!QT_CONFIG(graphs_3d_bars3d) && !QT_CONFIG(graphs_3d_scatter3d) && !QT_CONFIG(graphs_3d_surface3d))) && (QT_CONFIG(graphs_3d_scatter3d))
