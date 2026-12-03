//  Written by dev_tooling.RitualGenerator from the records of QtDataVisualiz
//  ation/6.12.0/QtDataVisualization/private/abstract3dcontroller_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtDataVisualization/6.12.0/QtDataVisualization/private/datavisualizationglobal_p.h>
#include <QtDataVisualization/QtDataVisualization>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDataVisualization/6.12.0/QtDataVisualization/private/abstract3dcontroller_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtDataVisualization/qabstract3dseries.h>
#include <QtDataVisualization/qabstract3daxis.h>
#include <QtDataVisualization/qabstract3dinputhandler.h>
#include <QtDataVisualization/q3dtheme.h>
#include <QtGui/qvectornd.h>
#include <QtDataVisualization/qcustom3ditem.h>
#include <QtCore/qlocale.h>
#include <QtCore/qpoint.h>
#include <QtGui/qcolor.h>
#include <QtGui/qbrush.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  Only a class built on Abstract3DController may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnAbstract3DController : Abstract3DController {
  using Abstract3DController::createDefaultAxis;
  using Abstract3DController::startRecordingRemovesAndInserts;
};

//  A Abstract3DController that Python can take functions over in. Every Abstract3DController
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteAbstract3DControllerCall0)(const void *, int *);
typedef void (*CuteAbstract3DControllerCall1)(const void *, GLuint, int *);
typedef void (*CuteAbstract3DControllerCall2)(const void *, int *);
typedef void (*CuteAbstract3DControllerCall3)(const void *, QAbstract3DSeries *, int *);
typedef void (*CuteAbstract3DControllerCall4)(const void *, int, QAbstract3DSeries *, int *);
typedef void (*CuteAbstract3DControllerCall5)(const void *, QAbstract3DSeries *, int *);
typedef bool (*CuteAbstract3DControllerCall6)(const void *, QAbstract3DSeries *, int *);
typedef void (*CuteAbstract3DControllerCall7)(const void *, QAbstract3DAxis *, int *);
typedef void * (*CuteAbstract3DControllerCall8)(const void *, int *);
typedef void (*CuteAbstract3DControllerCall9)(const void *, QAbstract3DAxis *, int *);
typedef void * (*CuteAbstract3DControllerCall10)(const void *, int *);
typedef void (*CuteAbstract3DControllerCall11)(const void *, QAbstract3DAxis *, int *);
typedef void * (*CuteAbstract3DControllerCall12)(const void *, int *);
typedef void (*CuteAbstract3DControllerCall13)(const void *, QAbstract3DAxis *, int *);
typedef void (*CuteAbstract3DControllerCall14)(const void *, QAbstract3DAxis *, int *);
typedef const QList<QAbstract3DAxis *> * (*CuteAbstract3DControllerCall15)(const void *, int *);
typedef void (*CuteAbstract3DControllerCall16)(const void *, QAbstract3DInputHandler *, int *);
typedef void (*CuteAbstract3DControllerCall17)(const void *, QAbstract3DInputHandler *, int *);
typedef void (*CuteAbstract3DControllerCall18)(const void *, QAbstract3DInputHandler *, int *);
typedef void * (*CuteAbstract3DControllerCall19)(const void *, int *);
typedef const QList<QAbstract3DInputHandler *> * (*CuteAbstract3DControllerCall20)(const void *, int *);
typedef void (*CuteAbstract3DControllerCall21)(const void *, Q3DTheme *, int *);
typedef void (*CuteAbstract3DControllerCall22)(const void *, Q3DTheme *, int *);
typedef void (*CuteAbstract3DControllerCall23)(const void *, Q3DTheme *, bool, int *);
typedef void * (*CuteAbstract3DControllerCall24)(const void *, int *);
typedef const QList<Q3DTheme *> * (*CuteAbstract3DControllerCall25)(const void *, int *);
typedef void (*CuteAbstract3DControllerCall26)(const void *, int, int *);
typedef int (*CuteAbstract3DControllerCall27)(const void *, int *);
typedef void (*CuteAbstract3DControllerCall28)(const void *, int, int *);
typedef void (*CuteAbstract3DControllerCall29)(const void *, int, int *);
typedef int (*CuteAbstract3DControllerCall30)(const void *, int *);
typedef bool (*CuteAbstract3DControllerCall31)(const void *, int *);
typedef void (*CuteAbstract3DControllerCall32)(const void *, int *);
typedef void (*CuteAbstract3DControllerCall33)(const void *, QMouseEvent *, int *);
typedef void (*CuteAbstract3DControllerCall34)(const void *, QTouchEvent *, int *);
typedef void (*CuteAbstract3DControllerCall35)(const void *, QMouseEvent *, const QPoint *, int *);
typedef void (*CuteAbstract3DControllerCall36)(const void *, QMouseEvent *, const QPoint *, int *);
typedef void (*CuteAbstract3DControllerCall37)(const void *, QMouseEvent *, const QPoint *, int *);
#if QT_CONFIG(wheelevent)
typedef void (*CuteAbstract3DControllerCall38)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(wheelevent)
typedef void (*CuteAbstract3DControllerCall39)(const void *, QObject *, int *);
typedef void (*CuteAbstract3DControllerCall40)(const void *, QObject *, int *);
typedef void (*CuteAbstract3DControllerCall41)(const void *, QObject *, int *);
typedef void (*CuteAbstract3DControllerCall42)(const void *, QObject *, int *);
typedef void (*CuteAbstract3DControllerCall43)(const void *, QObject *, int *);
typedef void (*CuteAbstract3DControllerCall44)(const void *, int, bool, int *);
typedef void (*CuteAbstract3DControllerCall45)(const void *, QObject *, int *);
typedef void (*CuteAbstract3DControllerCall46)(const void *, QObject *, int *);
typedef void (*CuteAbstract3DControllerCall47)(const void *, QObject *, int *);
typedef void (*CuteAbstract3DControllerCall48)(const void *, QObject *, int *);
typedef void (*CuteAbstract3DControllerCall49)(const void *, QObject *, int *);
typedef void (*CuteAbstract3DControllerCall50)(const void *, QObject *, int *);
typedef void (*CuteAbstract3DControllerCall51)(const void *, QObject *, int *);
typedef void (*CuteAbstract3DControllerCall52)(const void *, int *);
typedef void (*CuteAbstract3DControllerCall53)(const void *, int *);
typedef void (*CuteAbstract3DControllerCall54)(const void *, int *);
typedef void * (*CuteAbstract3DControllerCall55)(const void *, int, int *);
typedef void (*CuteAbstract3DControllerCall56)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteAbstract3DControllerCall57)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteAbstract3DControllerCall58)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteAbstract3DControllerCall59)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteAbstract3DControllerCall60)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteAbstract3DControllerCall61)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteAbstract3DControllerCall62)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteAbstract3DControllerCall63)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteAbstract3DController : public Abstract3DController {
public:
  using Abstract3DController::Abstract3DController;
  void *taken[64] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN20Abstract3DController19synchDataToRendererEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController6renderEj")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController16initializeOpenGLEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController9addSeriesEP17QAbstract3DSeries")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController12insertSeriesEiP17QAbstract3DSeries")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController12removeSeriesEP17QAbstract3DSeries")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController9hasSeriesEP17QAbstract3DSeries")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController8setAxisXEP15QAbstract3DAxis")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK20Abstract3DController5axisXEv")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController8setAxisYEP15QAbstract3DAxis")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK20Abstract3DController5axisYEv")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController8setAxisZEP15QAbstract3DAxis")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK20Abstract3DController5axisZEv")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController7addAxisEP15QAbstract3DAxis")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController11releaseAxisEP15QAbstract3DAxis")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK20Abstract3DController4axesEv")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController15addInputHandlerEP23QAbstract3DInputHandler")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController19releaseInputHandlerEP23QAbstract3DInputHandler")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController21setActiveInputHandlerEP23QAbstract3DInputHandler")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController18activeInputHandlerEv")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK20Abstract3DController13inputHandlersEv")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController8addThemeEP8Q3DTheme")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController12releaseThemeEP8Q3DTheme")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController14setActiveThemeEP8Q3DThemeb")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK20Abstract3DController11activeThemeEv")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK20Abstract3DController6themesEv")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController16setSelectionModeE6QFlagsIN16QAbstract3DGraph13SelectionFlagEE")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK20Abstract3DController13selectionModeEv")) {
      taken[27] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController16setShadowQualityEN16QAbstract3DGraph13ShadowQualityE")) {
      taken[28] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController18doSetShadowQualityEN16QAbstract3DGraph13ShadowQualityE")) {
      taken[29] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK20Abstract3DController13shadowQualityEv")) {
      taken[30] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK20Abstract3DController16shadowsSupportedEv")) {
      taken[31] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController14clearSelectionEv")) {
      taken[32] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[33] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController10touchEventEP11QTouchEvent")) {
      taken[34] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController15mousePressEventEP11QMouseEventRK6QPoint")) {
      taken[35] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController17mouseReleaseEventEP11QMouseEventRK6QPoint")) {
      taken[36] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController14mouseMoveEventEP11QMouseEventRK6QPoint")) {
      taken[37] = call;
      return true;
    }
#if QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN20Abstract3DController10wheelEventEP11QWheelEvent")) {
      taken[38] = call;
      return true;
    }
#endif  // QT_CONFIG(wheelevent)
    if (!std::strcmp(key, "_ZN20Abstract3DController30handleAxisTitleChangedBySenderEP7QObject")) {
      taken[39] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController31handleAxisLabelsChangedBySenderEP7QObject")) {
      taken[40] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController30handleAxisRangeChangedBySenderEP7QObject")) {
      taken[41] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController37handleAxisSegmentCountChangedBySenderEP7QObject")) {
      taken[42] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController40handleAxisSubSegmentCountChangedBySenderEP7QObject")) {
      taken[43] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController45handleAxisAutoAdjustRangeChangedInOrientationEN15QAbstract3DAxis15AxisOrientationEb")) {
      taken[44] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController36handleAxisLabelFormatChangedBySenderEP7QObject")) {
      taken[45] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController33handleAxisReversedChangedBySenderEP7QObject")) {
      taken[46] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController32handleAxisFormatterDirtyBySenderEP7QObject")) {
      taken[47] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController42handleAxisLabelAutoRotationChangedBySenderEP7QObject")) {
      taken[48] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController40handleAxisTitleVisibilityChangedBySenderEP7QObject")) {
      taken[49] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController35handleAxisTitleFixedChangedBySenderEP7QObject")) {
      taken[50] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController37handleSeriesVisibilityChangedBySenderEP7QObject")) {
      taken[51] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController18handlePendingClickEv")) {
      taken[52] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController31handlePendingGraphPositionQueryEv")) {
      taken[53] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController16adjustAxisRangesEv")) {
      taken[54] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController17createDefaultAxisEN15QAbstract3DAxis15AxisOrientationE")) {
      taken[55] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN20Abstract3DController31startRecordingRemovesAndInsertsEv")) {
      taken[56] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[57] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[58] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[59] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[60] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[61] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[62] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[63] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

  //  void Abstract3DController::synchDataToRenderer()
  void synchDataToRenderer() override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall0 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall0>(taken[0]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::synchDataToRenderer();
  }

  //  void Abstract3DController::render(const GLuint defaultFboHandle)
  void render(const GLuint defaultFboHandle) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall1 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall1>(taken[1]);
      cuteCall(this, defaultFboHandle, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::render(defaultFboHandle);
  }

  //  void Abstract3DController::initializeOpenGL()
  void initializeOpenGL() override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall2 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall2>(taken[2]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void Abstract3DController::addSeries(QAbstract3DSeries *series)
  void addSeries(QAbstract3DSeries *series) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall3 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall3>(taken[3]);
      cuteCall(this, series, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::addSeries(series);
  }

  //  void Abstract3DController::insertSeries(int index, QAbstract3DSeries
  //      *series)
  void insertSeries(int index, QAbstract3DSeries *series) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall4 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall4>(taken[4]);
      cuteCall(this, index, series, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::insertSeries(index, series);
  }

  //  void Abstract3DController::removeSeries(QAbstract3DSeries *series)
  void removeSeries(QAbstract3DSeries *series) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall5 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall5>(taken[5]);
      cuteCall(this, series, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::removeSeries(series);
  }

  //  bool Abstract3DController::hasSeries(QAbstract3DSeries *series)
  bool hasSeries(QAbstract3DSeries *series) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall6 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, series, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return Abstract3DController::hasSeries(series);
  }

  //  void Abstract3DController::setAxisX(QAbstract3DAxis *axis)
  void setAxisX(QAbstract3DAxis *axis) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall7 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall7>(taken[7]);
      cuteCall(this, axis, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::setAxisX(axis);
  }

  //  QAbstract3DAxis *Abstract3DController::axisX() const
  QAbstract3DAxis *axisX() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall8 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall8>(taken[8]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAbstract3DAxis *>(cuteGiven);
    }
    return Abstract3DController::axisX();
  }

  //  void Abstract3DController::setAxisY(QAbstract3DAxis *axis)
  void setAxisY(QAbstract3DAxis *axis) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall9 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall9>(taken[9]);
      cuteCall(this, axis, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::setAxisY(axis);
  }

  //  QAbstract3DAxis *Abstract3DController::axisY() const
  QAbstract3DAxis *axisY() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall10 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall10>(taken[10]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAbstract3DAxis *>(cuteGiven);
    }
    return Abstract3DController::axisY();
  }

  //  void Abstract3DController::setAxisZ(QAbstract3DAxis *axis)
  void setAxisZ(QAbstract3DAxis *axis) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall11 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall11>(taken[11]);
      cuteCall(this, axis, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::setAxisZ(axis);
  }

  //  QAbstract3DAxis *Abstract3DController::axisZ() const
  QAbstract3DAxis *axisZ() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall12 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall12>(taken[12]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAbstract3DAxis *>(cuteGiven);
    }
    return Abstract3DController::axisZ();
  }

  //  void Abstract3DController::addAxis(QAbstract3DAxis *axis)
  void addAxis(QAbstract3DAxis *axis) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall13 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall13>(taken[13]);
      cuteCall(this, axis, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::addAxis(axis);
  }

  //  void Abstract3DController::releaseAxis(QAbstract3DAxis *axis)
  void releaseAxis(QAbstract3DAxis *axis) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall14 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall14>(taken[14]);
      cuteCall(this, axis, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::releaseAxis(axis);
  }

  //  QList<QAbstract3DAxis *> Abstract3DController::axes() const
  QList<QAbstract3DAxis *> axes() const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall15 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall15>(taken[15]);
      const QList<QAbstract3DAxis *> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return Abstract3DController::axes();
  }

  //  void Abstract3DController::addInputHandler(QAbstract3DInputHandler
  //      *inputHandler)
  void addInputHandler(QAbstract3DInputHandler *inputHandler) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall16 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall16>(taken[16]);
      cuteCall(this, inputHandler, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::addInputHandler(inputHandler);
  }

  //  void
  //      Abstract3DController::releaseInputHandler(QAbstract3DInputHandler
  //      *inputHandler)
  void releaseInputHandler(QAbstract3DInputHandler *inputHandler) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall17 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall17>(taken[17]);
      cuteCall(this, inputHandler, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::releaseInputHandler(inputHandler);
  }

  //  void
  //      Abstract3DController::setActiveInputHandler(QAbstract3DInputHandl
  //      er *inputHandler)
  void setActiveInputHandler(
      QAbstract3DInputHandler *inputHandler) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall18 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall18>(taken[18]);
      cuteCall(this, inputHandler, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::setActiveInputHandler(inputHandler);
  }

  //  QAbstract3DInputHandler *Abstract3DController::activeInputHandler()
  QAbstract3DInputHandler *activeInputHandler() override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall19 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall19>(taken[19]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAbstract3DInputHandler *>(cuteGiven);
    }
    return Abstract3DController::activeInputHandler();
  }

  //  QList<QAbstract3DInputHandler *>
  //      Abstract3DController::inputHandlers() const
  QList<QAbstract3DInputHandler *> inputHandlers() const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall20 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall20>(taken[20]);
      const QList<QAbstract3DInputHandler *> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return Abstract3DController::inputHandlers();
  }

  //  void Abstract3DController::addTheme(Q3DTheme *theme)
  void addTheme(Q3DTheme *theme) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall21 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall21>(taken[21]);
      cuteCall(this, theme, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::addTheme(theme);
  }

  //  void Abstract3DController::releaseTheme(Q3DTheme *theme)
  void releaseTheme(Q3DTheme *theme) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall22 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall22>(taken[22]);
      cuteCall(this, theme, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::releaseTheme(theme);
  }

  //  void Abstract3DController::setActiveTheme(Q3DTheme *theme, bool
  //      force)
  void setActiveTheme(Q3DTheme *theme, bool force) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall23 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall23>(taken[23]);
      cuteCall(this, theme, force, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::setActiveTheme(theme, force);
  }

  //  Q3DTheme *Abstract3DController::activeTheme() const
  Q3DTheme *activeTheme() const override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall24 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall24>(taken[24]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<Q3DTheme *>(cuteGiven);
    }
    return Abstract3DController::activeTheme();
  }

  //  QList<Q3DTheme *> Abstract3DController::themes() const
  QList<Q3DTheme *> themes() const override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall25 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall25>(taken[25]);
      const QList<Q3DTheme *> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return Abstract3DController::themes();
  }

  //  void Abstract3DController::setSelectionMode(QAbstract3DGraph::Selecti
  //      onFlags mode)
  void setSelectionMode(QAbstract3DGraph::SelectionFlags mode) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall26 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall26>(taken[26]);
      cuteCall(this, static_cast<int>(mode.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::setSelectionMode(mode);
  }

  //  QAbstract3DGraph::SelectionFlags
  //      Abstract3DController::selectionMode() const
  QAbstract3DGraph::SelectionFlags selectionMode() const override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall27 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall27>(taken[27]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<QAbstract3DGraph::SelectionFlag>::fromInt(cuteGiven);
    }
    return Abstract3DController::selectionMode();
  }

  //  void Abstract3DController::setShadowQuality(QAbstract3DGraph::ShadowQ
  //      uality quality)
  void setShadowQuality(QAbstract3DGraph::ShadowQuality quality) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall28 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall28>(taken[28]);
      cuteCall(this, static_cast<int>(quality), &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::setShadowQuality(quality);
  }

  //  void Abstract3DController::doSetShadowQuality(QAbstract3DGraph::Shado
  //      wQuality quality)
  void doSetShadowQuality(QAbstract3DGraph::ShadowQuality quality) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall29 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall29>(taken[29]);
      cuteCall(this, static_cast<int>(quality), &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::doSetShadowQuality(quality);
  }

  //  QAbstract3DGraph::ShadowQuality Abstract3DController::shadowQuality()
  //      const
  QAbstract3DGraph::ShadowQuality shadowQuality() const override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall30 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall30>(taken[30]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QAbstract3DGraph::ShadowQuality>(cuteGiven);
    }
    return Abstract3DController::shadowQuality();
  }

  //  bool Abstract3DController::shadowsSupported() const
  bool shadowsSupported() const override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall31 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall31>(taken[31]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return Abstract3DController::shadowsSupported();
  }

  //  void Abstract3DController::clearSelection()
  void clearSelection() override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall32 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall32>(taken[32]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void Abstract3DController::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall33 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall33>(taken[33]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::mouseDoubleClickEvent(event);
  }

  //  void Abstract3DController::touchEvent(QTouchEvent *event)
  void touchEvent(QTouchEvent *event) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall34 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall34>(taken[34]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::touchEvent(event);
  }

  //  void Abstract3DController::mousePressEvent(QMouseEvent *event, const
  //      QPoint &mousePos)
  void mousePressEvent(QMouseEvent *event, const QPoint &mousePos) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall35 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall35>(taken[35]);
      cuteCall(this, event, &mousePos, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::mousePressEvent(event, mousePos);
  }

  //  void Abstract3DController::mouseReleaseEvent(QMouseEvent *event,
  //      const QPoint &mousePos)
  void mouseReleaseEvent(
      QMouseEvent *event,
      const QPoint &mousePos) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall36 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall36>(taken[36]);
      cuteCall(this, event, &mousePos, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::mouseReleaseEvent(event, mousePos);
  }

  //  void Abstract3DController::mouseMoveEvent(QMouseEvent *event, const
  //      QPoint &mousePos)
  void mouseMoveEvent(QMouseEvent *event, const QPoint &mousePos) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall37 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall37>(taken[37]);
      cuteCall(this, event, &mousePos, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::mouseMoveEvent(event, mousePos);
  }

#if QT_CONFIG(wheelevent)
  //  void Abstract3DController::wheelEvent(QWheelEvent *event)
  void wheelEvent(QWheelEvent *event) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall38 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall38>(taken[38]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::wheelEvent(event);
  }
#endif  // QT_CONFIG(wheelevent)

  //  void Abstract3DController::handleAxisTitleChangedBySender(QObject
  //      *sender)
  void handleAxisTitleChangedBySender(QObject *sender) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall39 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall39>(taken[39]);
      cuteCall(this, sender, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::handleAxisTitleChangedBySender(sender);
  }

  //  void Abstract3DController::handleAxisLabelsChangedBySender(QObject
  //      *sender)
  void handleAxisLabelsChangedBySender(QObject *sender) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall40 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall40>(taken[40]);
      cuteCall(this, sender, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::handleAxisLabelsChangedBySender(sender);
  }

  //  void Abstract3DController::handleAxisRangeChangedBySender(QObject
  //      *sender)
  void handleAxisRangeChangedBySender(QObject *sender) override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall41 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall41>(taken[41]);
      cuteCall(this, sender, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::handleAxisRangeChangedBySender(sender);
  }

  //  void
  //      Abstract3DController::handleAxisSegmentCountChangedBySender(QObje
  //      ct *sender)
  void handleAxisSegmentCountChangedBySender(QObject *sender) override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall42 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall42>(taken[42]);
      cuteCall(this, sender, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::handleAxisSegmentCountChangedBySender(sender);
  }

  //  void Abstract3DController::handleAxisSubSegmentCountChangedBySender(Q
  //      Object *sender)
  void handleAxisSubSegmentCountChangedBySender(QObject *sender) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall43 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall43>(taken[43]);
      cuteCall(this, sender, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::handleAxisSubSegmentCountChangedBySender(sender);
  }

  //  void Abstract3DController::handleAxisAutoAdjustRangeChangedInOrientat
  //      ion(QAbstract3DAxis::AxisOrientation orientation, bool
  //      autoAdjust)
  void handleAxisAutoAdjustRangeChangedInOrientation(
      QAbstract3DAxis::AxisOrientation orientation,
      bool autoAdjust) override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall44 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall44>(taken[44]);
      cuteCall(this, static_cast<int>(orientation), autoAdjust, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void
  //      Abstract3DController::handleAxisLabelFormatChangedBySender(QObjec
  //      t *sender)
  void handleAxisLabelFormatChangedBySender(QObject *sender) override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall45 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall45>(taken[45]);
      cuteCall(this, sender, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::handleAxisLabelFormatChangedBySender(sender);
  }

  //  void Abstract3DController::handleAxisReversedChangedBySender(QObject
  //      *sender)
  void handleAxisReversedChangedBySender(QObject *sender) override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall46 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall46>(taken[46]);
      cuteCall(this, sender, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::handleAxisReversedChangedBySender(sender);
  }

  //  void Abstract3DController::handleAxisFormatterDirtyBySender(QObject
  //      *sender)
  void handleAxisFormatterDirtyBySender(QObject *sender) override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall47 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall47>(taken[47]);
      cuteCall(this, sender, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::handleAxisFormatterDirtyBySender(sender);
  }

  //  void Abstract3DController::handleAxisLabelAutoRotationChangedBySender
  //      (QObject *sender)
  void handleAxisLabelAutoRotationChangedBySender(QObject *sender) override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall48 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall48>(taken[48]);
      cuteCall(this, sender, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::handleAxisLabelAutoRotationChangedBySender(sender);
  }

  //  void Abstract3DController::handleAxisTitleVisibilityChangedBySender(Q
  //      Object *sender)
  void handleAxisTitleVisibilityChangedBySender(QObject *sender) override {
    if (taken[49]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall49 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall49>(taken[49]);
      cuteCall(this, sender, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::handleAxisTitleVisibilityChangedBySender(sender);
  }

  //  void
  //      Abstract3DController::handleAxisTitleFixedChangedBySender(QObject
  //      *sender)
  void handleAxisTitleFixedChangedBySender(QObject *sender) override {
    if (taken[50]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall50 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall50>(taken[50]);
      cuteCall(this, sender, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::handleAxisTitleFixedChangedBySender(sender);
  }

  //  void
  //      Abstract3DController::handleSeriesVisibilityChangedBySender(QObje
  //      ct *sender)
  void handleSeriesVisibilityChangedBySender(QObject *sender) override {
    if (taken[51]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall51 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall51>(taken[51]);
      cuteCall(this, sender, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::handleSeriesVisibilityChangedBySender(sender);
  }

  //  void Abstract3DController::handlePendingClick()
  void handlePendingClick() override {
    if (taken[52]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall52 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall52>(taken[52]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::handlePendingClick();
  }

  //  void Abstract3DController::handlePendingGraphPositionQuery()
  void handlePendingGraphPositionQuery() override {
    if (taken[53]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall53 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall53>(taken[53]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::handlePendingGraphPositionQuery();
  }

  //  void Abstract3DController::adjustAxisRanges()
  void adjustAxisRanges() override {
    if (taken[54]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall54 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall54>(taken[54]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  QAbstract3DAxis *Abstract3DController::createDefaultAxis(QAbstract3DA
  //      xis::AxisOrientation orientation)
  QAbstract3DAxis *createDefaultAxis(
      QAbstract3DAxis::AxisOrientation orientation) override {
    if (taken[55]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall55 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall55>(taken[55]);
      void * cuteGiven = cuteCall(this, static_cast<int>(orientation), &cuteHandled);
      if (cuteHandled) return static_cast<QAbstract3DAxis *>(cuteGiven);
    }
    return Abstract3DController::createDefaultAxis(orientation);
  }

  //  void Abstract3DController::startRecordingRemovesAndInserts()
  void startRecordingRemovesAndInserts() override {
    if (taken[56]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall56 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall56>(taken[56]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    Abstract3DController::startRecordingRemovesAndInserts();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[57]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall57 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall57>(taken[57]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[58]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall58 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall58>(taken[58]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[59]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall59 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall59>(taken[59]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[60]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall60 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall60>(taken[60]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[61]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall61 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall61>(taken[61]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[62]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall62 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall62>(taken[62]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[63]) {
      int cuteHandled = 0;
      CuteAbstract3DControllerCall63 cuteCall = reinterpret_cast<CuteAbstract3DControllerCall63>(taken[63]);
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
    return cuteClassMeta ? cuteClassMeta : Abstract3DController::metaObject();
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
    return Abstract3DController::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Abstract3DController::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK20Abstract3DController10metaObjectEv(
    const Abstract3DController *self) {
  return self->metaObject();
}

//  void *Abstract3DController::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN20Abstract3DController11qt_metacastEPKc(
    Abstract3DController *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Abstract3DController::qt_metacall(QMetaObject::Call a0, int a1, void
//      **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN20Abstract3DController11qt_metacallEN11QMetaObject4CallEiPPv(
    Abstract3DController *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Abstract3DController::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN20Abstract3DController2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Abstract3DController::tr(s, c, n));
}

//  Abstract3DController::Abstract3DController(QRect initialViewport,
//      Q3DScene *scene, QObject *parent)
extern "C" Q_DECL_EXPORT
Abstract3DController *ritual_ZN20Abstract3DControllerC1E5QRectP8Q3DSceneP7QObject(
    const QRect *initialViewport,
    Q3DScene *scene,
    QObject *parent) {
  return new CuteAbstract3DController(*initialViewport, scene, parent);
}

//  Abstract3DController::~Abstract3DController()
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DControllerD1Ev(Abstract3DController *self) {
  delete self;
}

//  bool Abstract3DController::isInitialized()
extern "C" Q_DECL_EXPORT
bool ritual_ZN20Abstract3DController13isInitializedEv(
    Abstract3DController *self) {
  return self->isInitialized();
}

//  void Abstract3DController::synchDataToRenderer()
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController19synchDataToRendererEv(
    Abstract3DController *self) {
  self->synchDataToRenderer();
}

//  void Abstract3DController::render(const GLuint defaultFboHandle)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController6renderEj(
    Abstract3DController *self,
    GLuint defaultFboHandle) {
  self->render(defaultFboHandle);
}

//  void Abstract3DController::initializeOpenGL()
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController16initializeOpenGLEv(
    Abstract3DController *self) {
  self->initializeOpenGL();
}

//  void Abstract3DController::setRenderer(Abstract3DRenderer *renderer)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController11setRendererEP18Abstract3DRenderer(
    Abstract3DController *self,
    Abstract3DRenderer *renderer) {
  self->setRenderer(renderer);
}

//  void Abstract3DController::addSeries(QAbstract3DSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController9addSeriesEP17QAbstract3DSeries(
    Abstract3DController *self,
    QAbstract3DSeries *series) {
  self->addSeries(series);
}

//  void Abstract3DController::insertSeries(int index, QAbstract3DSeries
//      *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController12insertSeriesEiP17QAbstract3DSeries(
    Abstract3DController *self,
    int index,
    QAbstract3DSeries *series) {
  self->insertSeries(index, series);
}

//  void Abstract3DController::removeSeries(QAbstract3DSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController12removeSeriesEP17QAbstract3DSeries(
    Abstract3DController *self,
    QAbstract3DSeries *series) {
  self->removeSeries(series);
}

//  bool Abstract3DController::hasSeries(QAbstract3DSeries *series)
extern "C" Q_DECL_EXPORT
bool ritual_ZN20Abstract3DController9hasSeriesEP17QAbstract3DSeries(
    Abstract3DController *self,
    QAbstract3DSeries *series) {
  return self->hasSeries(series);
}

//  QList<QAbstract3DSeries *> Abstract3DController::seriesList()
extern "C" Q_DECL_EXPORT
QList<QAbstract3DSeries *> *ritual_ZN20Abstract3DController10seriesListEv(
    Abstract3DController *self) {
  return new QList<QAbstract3DSeries *>(self->seriesList());
}

//  void Abstract3DController::setAxisX(QAbstract3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController8setAxisXEP15QAbstract3DAxis(
    Abstract3DController *self,
    QAbstract3DAxis *axis) {
  self->setAxisX(axis);
}

//  QAbstract3DAxis *Abstract3DController::axisX() const
extern "C" Q_DECL_EXPORT
QAbstract3DAxis *ritual_ZNK20Abstract3DController5axisXEv(
    const Abstract3DController *self) {
  return self->axisX();
}

//  void Abstract3DController::setAxisY(QAbstract3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController8setAxisYEP15QAbstract3DAxis(
    Abstract3DController *self,
    QAbstract3DAxis *axis) {
  self->setAxisY(axis);
}

//  QAbstract3DAxis *Abstract3DController::axisY() const
extern "C" Q_DECL_EXPORT
QAbstract3DAxis *ritual_ZNK20Abstract3DController5axisYEv(
    const Abstract3DController *self) {
  return self->axisY();
}

//  void Abstract3DController::setAxisZ(QAbstract3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController8setAxisZEP15QAbstract3DAxis(
    Abstract3DController *self,
    QAbstract3DAxis *axis) {
  self->setAxisZ(axis);
}

//  QAbstract3DAxis *Abstract3DController::axisZ() const
extern "C" Q_DECL_EXPORT
QAbstract3DAxis *ritual_ZNK20Abstract3DController5axisZEv(
    const Abstract3DController *self) {
  return self->axisZ();
}

//  void Abstract3DController::addAxis(QAbstract3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController7addAxisEP15QAbstract3DAxis(
    Abstract3DController *self,
    QAbstract3DAxis *axis) {
  self->addAxis(axis);
}

//  void Abstract3DController::releaseAxis(QAbstract3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController11releaseAxisEP15QAbstract3DAxis(
    Abstract3DController *self,
    QAbstract3DAxis *axis) {
  self->releaseAxis(axis);
}

//  QList<QAbstract3DAxis *> Abstract3DController::axes() const
extern "C" Q_DECL_EXPORT
QList<QAbstract3DAxis *> *ritual_ZNK20Abstract3DController4axesEv(
    const Abstract3DController *self) {
  return new QList<QAbstract3DAxis *>(self->axes());
}

//  void Abstract3DController::addInputHandler(QAbstract3DInputHandler
//      *inputHandler)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController15addInputHandlerEP23QAbstract3DInputHandler(
    Abstract3DController *self,
    QAbstract3DInputHandler *inputHandler) {
  self->addInputHandler(inputHandler);
}

//  void Abstract3DController::releaseInputHandler(QAbstract3DInputHandler
//      *inputHandler)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController19releaseInputHandlerEP23QAbstract3DInputHandler(
    Abstract3DController *self,
    QAbstract3DInputHandler *inputHandler) {
  self->releaseInputHandler(inputHandler);
}

//  void Abstract3DController::setActiveInputHandler(QAbstract3DInputHandler
//      *inputHandler)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController21setActiveInputHandlerEP23QAbstract3DInputHandler(
    Abstract3DController *self,
    QAbstract3DInputHandler *inputHandler) {
  self->setActiveInputHandler(inputHandler);
}

//  QAbstract3DInputHandler *Abstract3DController::activeInputHandler()
extern "C" Q_DECL_EXPORT
QAbstract3DInputHandler *ritual_ZN20Abstract3DController18activeInputHandlerEv(
    Abstract3DController *self) {
  return self->activeInputHandler();
}

//  QList<QAbstract3DInputHandler *> Abstract3DController::inputHandlers()
//      const
extern "C" Q_DECL_EXPORT
QList<QAbstract3DInputHandler *> *ritual_ZNK20Abstract3DController13inputHandlersEv(
    const Abstract3DController *self) {
  return new QList<QAbstract3DInputHandler *>(self->inputHandlers());
}

//  void Abstract3DController::addTheme(Q3DTheme *theme)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController8addThemeEP8Q3DTheme(
    Abstract3DController *self,
    Q3DTheme *theme) {
  self->addTheme(theme);
}

//  void Abstract3DController::releaseTheme(Q3DTheme *theme)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController12releaseThemeEP8Q3DTheme(
    Abstract3DController *self,
    Q3DTheme *theme) {
  self->releaseTheme(theme);
}

//  void Abstract3DController::setActiveTheme(Q3DTheme *theme, bool force)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController14setActiveThemeEP8Q3DThemeb(
    Abstract3DController *self,
    Q3DTheme *theme,
    bool force) {
  self->setActiveTheme(theme, force);
}

//  Q3DTheme *Abstract3DController::activeTheme() const
extern "C" Q_DECL_EXPORT
Q3DTheme *ritual_ZNK20Abstract3DController11activeThemeEv(
    const Abstract3DController *self) {
  return self->activeTheme();
}

//  QList<Q3DTheme *> Abstract3DController::themes() const
extern "C" Q_DECL_EXPORT
QList<Q3DTheme *> *ritual_ZNK20Abstract3DController6themesEv(
    const Abstract3DController *self) {
  return new QList<Q3DTheme *>(self->themes());
}

//  void
//      Abstract3DController::setSelectionMode(QAbstract3DGraph::SelectionFla
//      gs mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController16setSelectionModeE6QFlagsIN16QAbstract3DGraph13SelectionFlagEE(
    Abstract3DController *self,
    int mode) {
  self->setSelectionMode(
      QFlags<QAbstract3DGraph::SelectionFlag>::fromInt(mode));
}

//  QAbstract3DGraph::SelectionFlags Abstract3DController::selectionMode()
//      const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20Abstract3DController13selectionModeEv(
    const Abstract3DController *self) {
  return static_cast<int>(self->selectionMode().toInt());
}

//  void
//      Abstract3DController::setShadowQuality(QAbstract3DGraph::ShadowQualit
//      y quality)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController16setShadowQualityEN16QAbstract3DGraph13ShadowQualityE(
    Abstract3DController *self,
    QAbstract3DGraph::ShadowQuality quality) {
  self->setShadowQuality(quality);
}

//  void
//      Abstract3DController::doSetShadowQuality(QAbstract3DGraph::ShadowQual
//      ity quality)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController18doSetShadowQualityEN16QAbstract3DGraph13ShadowQualityE(
    Abstract3DController *self,
    QAbstract3DGraph::ShadowQuality quality) {
  self->doSetShadowQuality(quality);
}

//  QAbstract3DGraph::ShadowQuality Abstract3DController::shadowQuality()
//      const
extern "C" Q_DECL_EXPORT
QAbstract3DGraph::ShadowQuality ritual_ZNK20Abstract3DController13shadowQualityEv(
    const Abstract3DController *self) {
  return self->shadowQuality();
}

//  bool Abstract3DController::shadowsSupported() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20Abstract3DController16shadowsSupportedEv(
    const Abstract3DController *self) {
  return self->shadowsSupported();
}

//  void Abstract3DController::setOptimizationHints(QAbstract3DGraph::Optimiz
//      ationHints hints)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController20setOptimizationHintsE6QFlagsIN16QAbstract3DGraph16OptimizationHintEE(
    Abstract3DController *self,
    int hints) {
  self->setOptimizationHints(
      QFlags<QAbstract3DGraph::OptimizationHint>::fromInt(hints));
}

//  QAbstract3DGraph::OptimizationHints
//      Abstract3DController::optimizationHints() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20Abstract3DController17optimizationHintsEv(
    const Abstract3DController *self) {
  return static_cast<int>(self->optimizationHints().toInt());
}

//  bool Abstract3DController::isSlicingActive() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20Abstract3DController15isSlicingActiveEv(
    const Abstract3DController *self) {
  return self->isSlicingActive();
}

//  void Abstract3DController::setSlicingActive(bool isSlicing)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController16setSlicingActiveEb(
    Abstract3DController *self,
    bool isSlicing) {
  self->setSlicingActive(isSlicing);
}

//  Q3DScene *Abstract3DController::scene()
extern "C" Q_DECL_EXPORT
Q3DScene *ritual_ZN20Abstract3DController5sceneEv(
    Abstract3DController *self) {
  return self->scene();
}

//  void Abstract3DController::markDataDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController13markDataDirtyEv(
    Abstract3DController *self) {
  self->markDataDirty();
}

//  void Abstract3DController::markSeriesVisualsDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController22markSeriesVisualsDirtyEv(
    Abstract3DController *self) {
  self->markSeriesVisualsDirty();
}

//  void Abstract3DController::requestRender(QOpenGLFramebufferObject *fbo)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController13requestRenderEP24QOpenGLFramebufferObject(
    Abstract3DController *self,
    QOpenGLFramebufferObject *fbo) {
  self->requestRender(fbo);
}

//  int Abstract3DController::addCustomItem(QCustom3DItem *item)
extern "C" Q_DECL_EXPORT
int ritual_ZN20Abstract3DController13addCustomItemEP13QCustom3DItem(
    Abstract3DController *self,
    QCustom3DItem *item) {
  return self->addCustomItem(item);
}

//  void Abstract3DController::deleteCustomItems()
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController17deleteCustomItemsEv(
    Abstract3DController *self) {
  self->deleteCustomItems();
}

//  void Abstract3DController::deleteCustomItem(QCustom3DItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController16deleteCustomItemEP13QCustom3DItem(
    Abstract3DController *self,
    QCustom3DItem *item) {
  self->deleteCustomItem(item);
}

//  void Abstract3DController::deleteCustomItem(const QVector3D &position)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController16deleteCustomItemERK9QVector3D(
    Abstract3DController *self,
    const QVector3D *position) {
  self->deleteCustomItem(*position);
}

//  void Abstract3DController::releaseCustomItem(QCustom3DItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController17releaseCustomItemEP13QCustom3DItem(
    Abstract3DController *self,
    QCustom3DItem *item) {
  self->releaseCustomItem(item);
}

//  QList<QCustom3DItem *> Abstract3DController::customItems() const
extern "C" Q_DECL_EXPORT
QList<QCustom3DItem *> *ritual_ZNK20Abstract3DController11customItemsEv(
    const Abstract3DController *self) {
  return new QList<QCustom3DItem *>(self->customItems());
}

//  int Abstract3DController::selectedLabelIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20Abstract3DController18selectedLabelIndexEv(
    const Abstract3DController *self) {
  return self->selectedLabelIndex();
}

//  QAbstract3DAxis *Abstract3DController::selectedAxis() const
extern "C" Q_DECL_EXPORT
QAbstract3DAxis *ritual_ZNK20Abstract3DController12selectedAxisEv(
    const Abstract3DController *self) {
  return self->selectedAxis();
}

//  int Abstract3DController::selectedCustomItemIndex() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK20Abstract3DController23selectedCustomItemIndexEv(
    const Abstract3DController *self) {
  return self->selectedCustomItemIndex();
}

//  QCustom3DItem *Abstract3DController::selectedCustomItem() const
extern "C" Q_DECL_EXPORT
QCustom3DItem *ritual_ZNK20Abstract3DController18selectedCustomItemEv(
    const Abstract3DController *self) {
  return self->selectedCustomItem();
}

//  void Abstract3DController::setOrthoProjection(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController18setOrthoProjectionEb(
    Abstract3DController *self,
    bool enable) {
  self->setOrthoProjection(enable);
}

//  bool Abstract3DController::isOrthoProjection() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20Abstract3DController17isOrthoProjectionEv(
    const Abstract3DController *self) {
  return self->isOrthoProjection();
}

//  void Abstract3DController::setMeasureFps(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController13setMeasureFpsEb(
    Abstract3DController *self,
    bool enable) {
  self->setMeasureFps(enable);
}

//  bool Abstract3DController::measureFps() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20Abstract3DController10measureFpsEv(
    const Abstract3DController *self) {
  return self->measureFps();
}

//  qreal Abstract3DController::currentFps() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK20Abstract3DController10currentFpsEv(
    const Abstract3DController *self) {
  return self->currentFps();
}

//  QAbstract3DGraph::ElementType Abstract3DController::selectedElement()
//      const
extern "C" Q_DECL_EXPORT
QAbstract3DGraph::ElementType ritual_ZNK20Abstract3DController15selectedElementEv(
    const Abstract3DController *self) {
  return self->selectedElement();
}

//  void Abstract3DController::setAspectRatio(qreal ratio)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController14setAspectRatioEd(
    Abstract3DController *self,
    qreal ratio) {
  self->setAspectRatio(ratio);
}

//  qreal Abstract3DController::aspectRatio()
extern "C" Q_DECL_EXPORT
qreal ritual_ZN20Abstract3DController11aspectRatioEv(
    Abstract3DController *self) {
  return self->aspectRatio();
}

//  void Abstract3DController::setHorizontalAspectRatio(qreal ratio)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController24setHorizontalAspectRatioEd(
    Abstract3DController *self,
    qreal ratio) {
  self->setHorizontalAspectRatio(ratio);
}

//  qreal Abstract3DController::horizontalAspectRatio() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK20Abstract3DController21horizontalAspectRatioEv(
    const Abstract3DController *self) {
  return self->horizontalAspectRatio();
}

//  void Abstract3DController::setReflection(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController13setReflectionEb(
    Abstract3DController *self,
    bool enable) {
  self->setReflection(enable);
}

//  bool Abstract3DController::reflection() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20Abstract3DController10reflectionEv(
    const Abstract3DController *self) {
  return self->reflection();
}

//  void Abstract3DController::setReflectivity(qreal reflectivity)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController15setReflectivityEd(
    Abstract3DController *self,
    qreal reflectivity) {
  self->setReflectivity(reflectivity);
}

//  qreal Abstract3DController::reflectivity() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK20Abstract3DController12reflectivityEv(
    const Abstract3DController *self) {
  return self->reflectivity();
}

//  void Abstract3DController::setPolar(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController8setPolarEb(
    Abstract3DController *self,
    bool enable) {
  self->setPolar(enable);
}

//  bool Abstract3DController::isPolar() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20Abstract3DController7isPolarEv(
    const Abstract3DController *self) {
  return self->isPolar();
}

//  void Abstract3DController::setRadialLabelOffset(float offset)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController20setRadialLabelOffsetEf(
    Abstract3DController *self,
    float offset) {
  self->setRadialLabelOffset(offset);
}

//  float Abstract3DController::radialLabelOffset() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK20Abstract3DController17radialLabelOffsetEv(
    const Abstract3DController *self) {
  return self->radialLabelOffset();
}

//  void Abstract3DController::setLocale(const QLocale &locale)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController9setLocaleERK7QLocale(
    Abstract3DController *self,
    const QLocale *locale) {
  self->setLocale(*locale);
}

//  QLocale Abstract3DController::locale() const
extern "C" Q_DECL_EXPORT
QLocale *ritual_ZNK20Abstract3DController6localeEv(
    const Abstract3DController *self) {
  return new QLocale(self->locale());
}

//  QVector3D Abstract3DController::queriedGraphPosition() const
extern "C" Q_DECL_EXPORT
QVector3D *ritual_ZNK20Abstract3DController20queriedGraphPositionEv(
    const Abstract3DController *self) {
  return new QVector3D(self->queriedGraphPosition());
}

//  void Abstract3DController::setMargin(qreal margin)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController9setMarginEd(
    Abstract3DController *self,
    qreal margin) {
  self->setMargin(margin);
}

//  qreal Abstract3DController::margin() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK20Abstract3DController6marginEv(
    const Abstract3DController *self) {
  return self->margin();
}

//  void Abstract3DController::emitNeedRender()
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController14emitNeedRenderEv(
    Abstract3DController *self) {
  self->emitNeedRender();
}

//  void Abstract3DController::clearSelection()
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController14clearSelectionEv(
    Abstract3DController *self) {
  self->clearSelection();
}

//  void Abstract3DController::mouseDoubleClickEvent(QMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController21mouseDoubleClickEventEP11QMouseEvent(
    Abstract3DController *self,
    QMouseEvent *event) {
  self->mouseDoubleClickEvent(event);
}

//  void Abstract3DController::touchEvent(QTouchEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController10touchEventEP11QTouchEvent(
    Abstract3DController *self,
    QTouchEvent *event) {
  self->touchEvent(event);
}

//  void Abstract3DController::mousePressEvent(QMouseEvent *event, const
//      QPoint &mousePos)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController15mousePressEventEP11QMouseEventRK6QPoint(
    Abstract3DController *self,
    QMouseEvent *event,
    const QPoint *mousePos) {
  self->mousePressEvent(event, *mousePos);
}

//  void Abstract3DController::mouseReleaseEvent(QMouseEvent *event, const
//      QPoint &mousePos)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController17mouseReleaseEventEP11QMouseEventRK6QPoint(
    Abstract3DController *self,
    QMouseEvent *event,
    const QPoint *mousePos) {
  self->mouseReleaseEvent(event, *mousePos);
}

//  void Abstract3DController::mouseMoveEvent(QMouseEvent *event, const
//      QPoint &mousePos)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController14mouseMoveEventEP11QMouseEventRK6QPoint(
    Abstract3DController *self,
    QMouseEvent *event,
    const QPoint *mousePos) {
  self->mouseMoveEvent(event, *mousePos);
}

#if QT_CONFIG(wheelevent)
//  void Abstract3DController::wheelEvent(QWheelEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController10wheelEventEP11QWheelEvent(
    Abstract3DController *self,
    QWheelEvent *event) {
  self->wheelEvent(event);
}
#endif  // QT_CONFIG(wheelevent)

//  void Abstract3DController::handleAxisTitleChangedBySender(QObject
//      *sender)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController30handleAxisTitleChangedBySenderEP7QObject(
    Abstract3DController *self,
    QObject *sender) {
  self->handleAxisTitleChangedBySender(sender);
}

//  void Abstract3DController::handleAxisLabelsChangedBySender(QObject
//      *sender)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController31handleAxisLabelsChangedBySenderEP7QObject(
    Abstract3DController *self,
    QObject *sender) {
  self->handleAxisLabelsChangedBySender(sender);
}

//  void Abstract3DController::handleAxisRangeChangedBySender(QObject
//      *sender)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController30handleAxisRangeChangedBySenderEP7QObject(
    Abstract3DController *self,
    QObject *sender) {
  self->handleAxisRangeChangedBySender(sender);
}

//  void Abstract3DController::handleAxisSegmentCountChangedBySender(QObject
//      *sender)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController37handleAxisSegmentCountChangedBySenderEP7QObject(
    Abstract3DController *self,
    QObject *sender) {
  self->handleAxisSegmentCountChangedBySender(sender);
}

//  void
//      Abstract3DController::handleAxisSubSegmentCountChangedBySender(QObjec
//      t *sender)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController40handleAxisSubSegmentCountChangedBySenderEP7QObject(
    Abstract3DController *self,
    QObject *sender) {
  self->handleAxisSubSegmentCountChangedBySender(sender);
}

//  void Abstract3DController::handleAxisAutoAdjustRangeChangedInOrientation(
//      QAbstract3DAxis::AxisOrientation orientation, bool autoAdjust)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController45handleAxisAutoAdjustRangeChangedInOrientationEN15QAbstract3DAxis15AxisOrientationEb(
    Abstract3DController *self,
    QAbstract3DAxis::AxisOrientation orientation,
    bool autoAdjust) {
  self->handleAxisAutoAdjustRangeChangedInOrientation(
      orientation,
      autoAdjust);
}

//  void Abstract3DController::handleAxisLabelFormatChangedBySender(QObject
//      *sender)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController36handleAxisLabelFormatChangedBySenderEP7QObject(
    Abstract3DController *self,
    QObject *sender) {
  self->handleAxisLabelFormatChangedBySender(sender);
}

//  void Abstract3DController::handleAxisReversedChangedBySender(QObject
//      *sender)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController33handleAxisReversedChangedBySenderEP7QObject(
    Abstract3DController *self,
    QObject *sender) {
  self->handleAxisReversedChangedBySender(sender);
}

//  void Abstract3DController::handleAxisFormatterDirtyBySender(QObject
//      *sender)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController32handleAxisFormatterDirtyBySenderEP7QObject(
    Abstract3DController *self,
    QObject *sender) {
  self->handleAxisFormatterDirtyBySender(sender);
}

//  void
//      Abstract3DController::handleAxisLabelAutoRotationChangedBySender(QObj
//      ect *sender)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController42handleAxisLabelAutoRotationChangedBySenderEP7QObject(
    Abstract3DController *self,
    QObject *sender) {
  self->handleAxisLabelAutoRotationChangedBySender(sender);
}

//  void
//      Abstract3DController::handleAxisTitleVisibilityChangedBySender(QObjec
//      t *sender)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController40handleAxisTitleVisibilityChangedBySenderEP7QObject(
    Abstract3DController *self,
    QObject *sender) {
  self->handleAxisTitleVisibilityChangedBySender(sender);
}

//  void Abstract3DController::handleAxisTitleFixedChangedBySender(QObject
//      *sender)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController35handleAxisTitleFixedChangedBySenderEP7QObject(
    Abstract3DController *self,
    QObject *sender) {
  self->handleAxisTitleFixedChangedBySender(sender);
}

//  void Abstract3DController::handleSeriesVisibilityChangedBySender(QObject
//      *sender)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController37handleSeriesVisibilityChangedBySenderEP7QObject(
    Abstract3DController *self,
    QObject *sender) {
  self->handleSeriesVisibilityChangedBySender(sender);
}

//  void Abstract3DController::handlePendingClick()
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController18handlePendingClickEv(
    Abstract3DController *self) {
  self->handlePendingClick();
}

//  void Abstract3DController::handlePendingGraphPositionQuery()
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController31handlePendingGraphPositionQueryEv(
    Abstract3DController *self) {
  self->handlePendingGraphPositionQuery();
}

//  void Abstract3DController::adjustAxisRanges()
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController16adjustAxisRangesEv(
    Abstract3DController *self) {
  self->adjustAxisRanges();
}

//  void Abstract3DController::markSeriesItemLabelsDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController25markSeriesItemLabelsDirtyEv(
    Abstract3DController *self) {
  self->markSeriesItemLabelsDirty();
}

//  bool Abstract3DController::isOpenGLES() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK20Abstract3DController10isOpenGLESEv(
    const Abstract3DController *self) {
  return self->isOpenGLES();
}

//  void Abstract3DController::destroyRenderer()
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController15destroyRendererEv(
    Abstract3DController *self) {
  self->destroyRenderer();
}

//  void Abstract3DController::handleAxisTitleChanged(const QString &title)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController22handleAxisTitleChangedERK7QString(
    Abstract3DController *self,
    const QString *title) {
  self->handleAxisTitleChanged(*title);
}

//  void Abstract3DController::handleAxisLabelsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController23handleAxisLabelsChangedEv(
    Abstract3DController *self) {
  self->handleAxisLabelsChanged();
}

//  void Abstract3DController::handleAxisRangeChanged(float min, float max)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController22handleAxisRangeChangedEff(
    Abstract3DController *self,
    float min,
    float max) {
  self->handleAxisRangeChanged(min, max);
}

//  void Abstract3DController::handleAxisSegmentCountChanged(int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController29handleAxisSegmentCountChangedEi(
    Abstract3DController *self,
    int count) {
  self->handleAxisSegmentCountChanged(count);
}

//  void Abstract3DController::handleAxisSubSegmentCountChanged(int count)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController32handleAxisSubSegmentCountChangedEi(
    Abstract3DController *self,
    int count) {
  self->handleAxisSubSegmentCountChanged(count);
}

//  void Abstract3DController::handleAxisAutoAdjustRangeChanged(bool
//      autoAdjust)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController32handleAxisAutoAdjustRangeChangedEb(
    Abstract3DController *self,
    bool autoAdjust) {
  self->handleAxisAutoAdjustRangeChanged(autoAdjust);
}

//  void Abstract3DController::handleAxisLabelFormatChanged(const QString
//      &format)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController28handleAxisLabelFormatChangedERK7QString(
    Abstract3DController *self,
    const QString *format) {
  self->handleAxisLabelFormatChanged(*format);
}

//  void Abstract3DController::handleAxisReversedChanged(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController25handleAxisReversedChangedEb(
    Abstract3DController *self,
    bool enable) {
  self->handleAxisReversedChanged(enable);
}

//  void Abstract3DController::handleAxisFormatterDirty()
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController24handleAxisFormatterDirtyEv(
    Abstract3DController *self) {
  self->handleAxisFormatterDirty();
}

//  void Abstract3DController::handleAxisLabelAutoRotationChanged(float
//      angle)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController34handleAxisLabelAutoRotationChangedEf(
    Abstract3DController *self,
    float angle) {
  self->handleAxisLabelAutoRotationChanged(angle);
}

//  void Abstract3DController::handleAxisTitleVisibilityChanged(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController32handleAxisTitleVisibilityChangedEb(
    Abstract3DController *self,
    bool visible) {
  self->handleAxisTitleVisibilityChanged(visible);
}

//  void Abstract3DController::handleAxisTitleFixedChanged(bool fixed)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController27handleAxisTitleFixedChangedEb(
    Abstract3DController *self,
    bool fixed) {
  self->handleAxisTitleFixedChanged(fixed);
}

//  void Abstract3DController::handleInputViewChanged(QAbstract3DInputHandler
//      ::InputView view)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController22handleInputViewChangedEN23QAbstract3DInputHandler9InputViewE(
    Abstract3DController *self,
    QAbstract3DInputHandler::InputView view) {
  self->handleInputViewChanged(view);
}

//  void Abstract3DController::handleInputPositionChanged(const QPoint
//      &position)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController26handleInputPositionChangedERK6QPoint(
    Abstract3DController *self,
    const QPoint *position) {
  self->handleInputPositionChanged(*position);
}

//  void Abstract3DController::handleSeriesVisibilityChanged(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController29handleSeriesVisibilityChangedEb(
    Abstract3DController *self,
    bool visible) {
  self->handleSeriesVisibilityChanged(visible);
}

//  void
//      Abstract3DController::handleThemeColorStyleChanged(Q3DTheme::ColorSty
//      le style)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController28handleThemeColorStyleChangedEN8Q3DTheme10ColorStyleE(
    Abstract3DController *self,
    Q3DTheme::ColorStyle style) {
  self->handleThemeColorStyleChanged(style);
}

//  void Abstract3DController::handleThemeBaseColorsChanged(const
//      QList<QColor> &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController28handleThemeBaseColorsChangedERK5QListI6QColorE(
    Abstract3DController *self,
    const QList<QColor> *color) {
  self->handleThemeBaseColorsChanged(*color);
}

//  void Abstract3DController::handleThemeBaseGradientsChanged(const
//      QList<QLinearGradient> &gradient)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController31handleThemeBaseGradientsChangedERK5QListI15QLinearGradientE(
    Abstract3DController *self,
    const QList<QLinearGradient> *gradient) {
  self->handleThemeBaseGradientsChanged(*gradient);
}

//  void Abstract3DController::handleThemeSingleHighlightColorChanged(const
//      QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController38handleThemeSingleHighlightColorChangedERK6QColor(
    Abstract3DController *self,
    const QColor *color) {
  self->handleThemeSingleHighlightColorChanged(*color);
}

//  void
//      Abstract3DController::handleThemeSingleHighlightGradientChanged(const
//      QLinearGradient &gradient)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController41handleThemeSingleHighlightGradientChangedERK15QLinearGradient(
    Abstract3DController *self,
    const QLinearGradient *gradient) {
  self->handleThemeSingleHighlightGradientChanged(*gradient);
}

//  void Abstract3DController::handleThemeMultiHighlightColorChanged(const
//      QColor &color)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController37handleThemeMultiHighlightColorChangedERK6QColor(
    Abstract3DController *self,
    const QColor *color) {
  self->handleThemeMultiHighlightColorChanged(*color);
}

//  void Abstract3DController::handleThemeMultiHighlightGradientChanged(const
//      QLinearGradient &gradient)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController40handleThemeMultiHighlightGradientChangedERK15QLinearGradient(
    Abstract3DController *self,
    const QLinearGradient *gradient) {
  self->handleThemeMultiHighlightGradientChanged(*gradient);
}

//  void Abstract3DController::handleThemeTypeChanged(Q3DTheme::Theme theme)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController22handleThemeTypeChangedEN8Q3DTheme5ThemeE(
    Abstract3DController *self,
    Q3DTheme::Theme theme) {
  self->handleThemeTypeChanged(theme);
}

//  void Abstract3DController::handleRequestShadowQuality(QAbstract3DGraph::S
//      hadowQuality quality)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController26handleRequestShadowQualityEN16QAbstract3DGraph13ShadowQualityE(
    Abstract3DController *self,
    QAbstract3DGraph::ShadowQuality quality) {
  self->handleRequestShadowQuality(quality);
}

//  void Abstract3DController::updateCustomItem()
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController16updateCustomItemEv(
    Abstract3DController *self) {
  self->updateCustomItem();
}

//  void Abstract3DController::shadowQualityChanged(QAbstract3DGraph::ShadowQ
//      uality quality)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController20shadowQualityChangedEN16QAbstract3DGraph13ShadowQualityE(
    Abstract3DController *self,
    QAbstract3DGraph::ShadowQuality quality) {
  self->shadowQualityChanged(quality);
}

//  void
//      Abstract3DController::activeInputHandlerChanged(QAbstract3DInputHandl
//      er *inputHandler)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController25activeInputHandlerChangedEP23QAbstract3DInputHandler(
    Abstract3DController *self,
    QAbstract3DInputHandler *inputHandler) {
  self->activeInputHandlerChanged(inputHandler);
}

//  void Abstract3DController::activeThemeChanged(Q3DTheme *activeTheme)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController18activeThemeChangedEP8Q3DTheme(
    Abstract3DController *self,
    Q3DTheme *activeTheme) {
  self->activeThemeChanged(activeTheme);
}

//  void Abstract3DController::selectionModeChanged(QAbstract3DGraph::Selecti
//      onFlags mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController20selectionModeChangedE6QFlagsIN16QAbstract3DGraph13SelectionFlagEE(
    Abstract3DController *self,
    int mode) {
  self->selectionModeChanged(
      QFlags<QAbstract3DGraph::SelectionFlag>::fromInt(mode));
}

//  void Abstract3DController::needRender()
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController10needRenderEv(
    Abstract3DController *self) {
  self->needRender();
}

//  void Abstract3DController::axisXChanged(QAbstract3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController12axisXChangedEP15QAbstract3DAxis(
    Abstract3DController *self,
    QAbstract3DAxis *axis) {
  self->axisXChanged(axis);
}

//  void Abstract3DController::axisYChanged(QAbstract3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController12axisYChangedEP15QAbstract3DAxis(
    Abstract3DController *self,
    QAbstract3DAxis *axis) {
  self->axisYChanged(axis);
}

//  void Abstract3DController::axisZChanged(QAbstract3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController12axisZChangedEP15QAbstract3DAxis(
    Abstract3DController *self,
    QAbstract3DAxis *axis) {
  self->axisZChanged(axis);
}

//  void Abstract3DController::elementSelected(QAbstract3DGraph::ElementType
//      type)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController15elementSelectedEN16QAbstract3DGraph11ElementTypeE(
    Abstract3DController *self,
    QAbstract3DGraph::ElementType type) {
  self->elementSelected(type);
}

//  void Abstract3DController::measureFpsChanged(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController17measureFpsChangedEb(
    Abstract3DController *self,
    bool enabled) {
  self->measureFpsChanged(enabled);
}

//  void Abstract3DController::currentFpsChanged(qreal fps)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController17currentFpsChangedEd(
    Abstract3DController *self,
    qreal fps) {
  self->currentFpsChanged(fps);
}

//  void Abstract3DController::orthoProjectionChanged(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController22orthoProjectionChangedEb(
    Abstract3DController *self,
    bool enabled) {
  self->orthoProjectionChanged(enabled);
}

//  void Abstract3DController::aspectRatioChanged(qreal ratio)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController18aspectRatioChangedEd(
    Abstract3DController *self,
    qreal ratio) {
  self->aspectRatioChanged(ratio);
}

//  void Abstract3DController::horizontalAspectRatioChanged(qreal ratio)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController28horizontalAspectRatioChangedEd(
    Abstract3DController *self,
    qreal ratio) {
  self->horizontalAspectRatioChanged(ratio);
}

//  void Abstract3DController::optimizationHintsChanged(QAbstract3DGraph::Opt
//      imizationHints hints)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController24optimizationHintsChangedE6QFlagsIN16QAbstract3DGraph16OptimizationHintEE(
    Abstract3DController *self,
    int hints) {
  self->optimizationHintsChanged(
      QFlags<QAbstract3DGraph::OptimizationHint>::fromInt(hints));
}

//  void Abstract3DController::polarChanged(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController12polarChangedEb(
    Abstract3DController *self,
    bool enabled) {
  self->polarChanged(enabled);
}

//  void Abstract3DController::radialLabelOffsetChanged(float offset)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController24radialLabelOffsetChangedEf(
    Abstract3DController *self,
    float offset) {
  self->radialLabelOffsetChanged(offset);
}

//  void Abstract3DController::reflectionChanged(bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController17reflectionChangedEb(
    Abstract3DController *self,
    bool enabled) {
  self->reflectionChanged(enabled);
}

//  void Abstract3DController::reflectivityChanged(qreal reflectivity)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController19reflectivityChangedEd(
    Abstract3DController *self,
    qreal reflectivity) {
  self->reflectivityChanged(reflectivity);
}

//  void Abstract3DController::localeChanged(const QLocale &locale)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController13localeChangedERK7QLocale(
    Abstract3DController *self,
    const QLocale *locale) {
  self->localeChanged(*locale);
}

//  void Abstract3DController::queriedGraphPositionChanged(const QVector3D
//      &data)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController27queriedGraphPositionChangedERK9QVector3D(
    Abstract3DController *self,
    const QVector3D *data) {
  self->queriedGraphPositionChanged(*data);
}

//  void Abstract3DController::marginChanged(qreal margin)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController13marginChangedEd(
    Abstract3DController *self,
    qreal margin) {
  self->marginChanged(margin);
}

//  QAbstract3DAxis
//      *Abstract3DController::createDefaultAxis(QAbstract3DAxis::AxisOrienta
//      tion orientation)
extern "C" Q_DECL_EXPORT
QAbstract3DAxis *ritual_ZN20Abstract3DController17createDefaultAxisEN15QAbstract3DAxis15AxisOrientationE(
    Abstract3DController *self,
    QAbstract3DAxis::AxisOrientation orientation) {
  return self->createDefaultAxis(orientation);
}

//  QValue3DAxis *Abstract3DController::createDefaultValueAxis()
extern "C" Q_DECL_EXPORT
QValue3DAxis *ritual_ZN20Abstract3DController22createDefaultValueAxisEv(
    Abstract3DController *self) {
  return self->createDefaultValueAxis();
}

//  QCategory3DAxis *Abstract3DController::createDefaultCategoryAxis()
extern "C" Q_DECL_EXPORT
QCategory3DAxis *ritual_ZN20Abstract3DController25createDefaultCategoryAxisEv(
    Abstract3DController *self) {
  return self->createDefaultCategoryAxis();
}

//  void Abstract3DController::startRecordingRemovesAndInserts()
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController31startRecordingRemovesAndInsertsEv(
    Abstract3DController *self) {
  self->startRecordingRemovesAndInserts();
}

//  void Abstract3DController::setAxisHelper(QAbstract3DAxis::AxisOrientation
//      orientation, QAbstract3DAxis *axis, QAbstract3DAxis **axisPtr)
extern "C" Q_DECL_EXPORT
void ritual_ZN20Abstract3DController13setAxisHelperEN15QAbstract3DAxis15AxisOrientationEPS0_PS2_(
    Abstract3DController *self,
    QAbstract3DAxis::AxisOrientation orientation,
    QAbstract3DAxis *axis,
    QAbstract3DAxis **axisPtr) {
  self->setAxisHelper(orientation, axis, axisPtr);
}

//  a Python function taken by a CuteAbstract3DController, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Abstract3DController(
    Abstract3DController *self,
    const char *key,
    void *call) {
  return static_cast<CuteAbstract3DController *>(self)->take(key, call);
}

//  the method list moc wrote for Abstract3DController, for the extra method
//      lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Abstract3DController() {
  return &Abstract3DController::staticMetaObject;
}

//  void Abstract3DController::synchDataToRenderer()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController19synchDataToRendererEv(
    Abstract3DController *self) {
  self->Abstract3DController::synchDataToRenderer();
}

//  void Abstract3DController::render(const GLuint defaultFboHandle)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController6renderEj(
    Abstract3DController *self,
    GLuint defaultFboHandle) {
  self->Abstract3DController::render(defaultFboHandle);
}

//  void Abstract3DController::addSeries(QAbstract3DSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController9addSeriesEP17QAbstract3DSeries(
    Abstract3DController *self,
    QAbstract3DSeries *series) {
  self->Abstract3DController::addSeries(series);
}

//  void Abstract3DController::insertSeries(int index, QAbstract3DSeries
//      *series)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController12insertSeriesEiP17QAbstract3DSeries(
    Abstract3DController *self,
    int index,
    QAbstract3DSeries *series) {
  self->Abstract3DController::insertSeries(index, series);
}

//  void Abstract3DController::removeSeries(QAbstract3DSeries *series)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController12removeSeriesEP17QAbstract3DSeries(
    Abstract3DController *self,
    QAbstract3DSeries *series) {
  self->Abstract3DController::removeSeries(series);
}

//  bool Abstract3DController::hasSeries(QAbstract3DSeries *series)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN20Abstract3DController9hasSeriesEP17QAbstract3DSeries(
    Abstract3DController *self,
    QAbstract3DSeries *series) {
  return self->Abstract3DController::hasSeries(series);
}

//  void Abstract3DController::setAxisX(QAbstract3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController8setAxisXEP15QAbstract3DAxis(
    Abstract3DController *self,
    QAbstract3DAxis *axis) {
  self->Abstract3DController::setAxisX(axis);
}

//  QAbstract3DAxis *Abstract3DController::axisX() const
extern "C" Q_DECL_EXPORT
QAbstract3DAxis *ritual_own_ZNK20Abstract3DController5axisXEv(
    const Abstract3DController *self) {
  return self->Abstract3DController::axisX();
}

//  void Abstract3DController::setAxisY(QAbstract3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController8setAxisYEP15QAbstract3DAxis(
    Abstract3DController *self,
    QAbstract3DAxis *axis) {
  self->Abstract3DController::setAxisY(axis);
}

//  QAbstract3DAxis *Abstract3DController::axisY() const
extern "C" Q_DECL_EXPORT
QAbstract3DAxis *ritual_own_ZNK20Abstract3DController5axisYEv(
    const Abstract3DController *self) {
  return self->Abstract3DController::axisY();
}

//  void Abstract3DController::setAxisZ(QAbstract3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController8setAxisZEP15QAbstract3DAxis(
    Abstract3DController *self,
    QAbstract3DAxis *axis) {
  self->Abstract3DController::setAxisZ(axis);
}

//  QAbstract3DAxis *Abstract3DController::axisZ() const
extern "C" Q_DECL_EXPORT
QAbstract3DAxis *ritual_own_ZNK20Abstract3DController5axisZEv(
    const Abstract3DController *self) {
  return self->Abstract3DController::axisZ();
}

//  void Abstract3DController::addAxis(QAbstract3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController7addAxisEP15QAbstract3DAxis(
    Abstract3DController *self,
    QAbstract3DAxis *axis) {
  self->Abstract3DController::addAxis(axis);
}

//  void Abstract3DController::releaseAxis(QAbstract3DAxis *axis)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController11releaseAxisEP15QAbstract3DAxis(
    Abstract3DController *self,
    QAbstract3DAxis *axis) {
  self->Abstract3DController::releaseAxis(axis);
}

//  void Abstract3DController::addInputHandler(QAbstract3DInputHandler
//      *inputHandler)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController15addInputHandlerEP23QAbstract3DInputHandler(
    Abstract3DController *self,
    QAbstract3DInputHandler *inputHandler) {
  self->Abstract3DController::addInputHandler(inputHandler);
}

//  void Abstract3DController::releaseInputHandler(QAbstract3DInputHandler
//      *inputHandler)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController19releaseInputHandlerEP23QAbstract3DInputHandler(
    Abstract3DController *self,
    QAbstract3DInputHandler *inputHandler) {
  self->Abstract3DController::releaseInputHandler(inputHandler);
}

//  void Abstract3DController::setActiveInputHandler(QAbstract3DInputHandler
//      *inputHandler)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController21setActiveInputHandlerEP23QAbstract3DInputHandler(
    Abstract3DController *self,
    QAbstract3DInputHandler *inputHandler) {
  self->Abstract3DController::setActiveInputHandler(inputHandler);
}

//  QAbstract3DInputHandler *Abstract3DController::activeInputHandler()
extern "C" Q_DECL_EXPORT
QAbstract3DInputHandler *ritual_own_ZN20Abstract3DController18activeInputHandlerEv(
    Abstract3DController *self) {
  return self->Abstract3DController::activeInputHandler();
}

//  void Abstract3DController::addTheme(Q3DTheme *theme)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController8addThemeEP8Q3DTheme(
    Abstract3DController *self,
    Q3DTheme *theme) {
  self->Abstract3DController::addTheme(theme);
}

//  void Abstract3DController::releaseTheme(Q3DTheme *theme)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController12releaseThemeEP8Q3DTheme(
    Abstract3DController *self,
    Q3DTheme *theme) {
  self->Abstract3DController::releaseTheme(theme);
}

//  void Abstract3DController::setActiveTheme(Q3DTheme *theme, bool force)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController14setActiveThemeEP8Q3DThemeb(
    Abstract3DController *self,
    Q3DTheme *theme,
    bool force) {
  self->Abstract3DController::setActiveTheme(theme, force);
}

//  Q3DTheme *Abstract3DController::activeTheme() const
extern "C" Q_DECL_EXPORT
Q3DTheme *ritual_own_ZNK20Abstract3DController11activeThemeEv(
    const Abstract3DController *self) {
  return self->Abstract3DController::activeTheme();
}

//  void
//      Abstract3DController::setSelectionMode(QAbstract3DGraph::SelectionFla
//      gs mode)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController16setSelectionModeE6QFlagsIN16QAbstract3DGraph13SelectionFlagEE(
    Abstract3DController *self,
    int mode) {
  self->Abstract3DController::setSelectionMode(
      QFlags<QAbstract3DGraph::SelectionFlag>::fromInt(mode));
}

//  QAbstract3DGraph::SelectionFlags Abstract3DController::selectionMode()
//      const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK20Abstract3DController13selectionModeEv(
    const Abstract3DController *self) {
  return static_cast<int>(
      self->Abstract3DController::selectionMode().toInt());
}

//  void
//      Abstract3DController::setShadowQuality(QAbstract3DGraph::ShadowQualit
//      y quality)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController16setShadowQualityEN16QAbstract3DGraph13ShadowQualityE(
    Abstract3DController *self,
    QAbstract3DGraph::ShadowQuality quality) {
  self->Abstract3DController::setShadowQuality(quality);
}

//  void
//      Abstract3DController::doSetShadowQuality(QAbstract3DGraph::ShadowQual
//      ity quality)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController18doSetShadowQualityEN16QAbstract3DGraph13ShadowQualityE(
    Abstract3DController *self,
    QAbstract3DGraph::ShadowQuality quality) {
  self->Abstract3DController::doSetShadowQuality(quality);
}

//  QAbstract3DGraph::ShadowQuality Abstract3DController::shadowQuality()
//      const
extern "C" Q_DECL_EXPORT
QAbstract3DGraph::ShadowQuality ritual_own_ZNK20Abstract3DController13shadowQualityEv(
    const Abstract3DController *self) {
  return self->Abstract3DController::shadowQuality();
}

//  bool Abstract3DController::shadowsSupported() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK20Abstract3DController16shadowsSupportedEv(
    const Abstract3DController *self) {
  return self->Abstract3DController::shadowsSupported();
}

//  void Abstract3DController::mouseDoubleClickEvent(QMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController21mouseDoubleClickEventEP11QMouseEvent(
    Abstract3DController *self,
    QMouseEvent *event) {
  self->Abstract3DController::mouseDoubleClickEvent(event);
}

//  void Abstract3DController::touchEvent(QTouchEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController10touchEventEP11QTouchEvent(
    Abstract3DController *self,
    QTouchEvent *event) {
  self->Abstract3DController::touchEvent(event);
}

//  void Abstract3DController::mousePressEvent(QMouseEvent *event, const
//      QPoint &mousePos)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController15mousePressEventEP11QMouseEventRK6QPoint(
    Abstract3DController *self,
    QMouseEvent *event,
    const QPoint *mousePos) {
  self->Abstract3DController::mousePressEvent(event, *mousePos);
}

//  void Abstract3DController::mouseReleaseEvent(QMouseEvent *event, const
//      QPoint &mousePos)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController17mouseReleaseEventEP11QMouseEventRK6QPoint(
    Abstract3DController *self,
    QMouseEvent *event,
    const QPoint *mousePos) {
  self->Abstract3DController::mouseReleaseEvent(event, *mousePos);
}

//  void Abstract3DController::mouseMoveEvent(QMouseEvent *event, const
//      QPoint &mousePos)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController14mouseMoveEventEP11QMouseEventRK6QPoint(
    Abstract3DController *self,
    QMouseEvent *event,
    const QPoint *mousePos) {
  self->Abstract3DController::mouseMoveEvent(event, *mousePos);
}

#if QT_CONFIG(wheelevent)
//  void Abstract3DController::wheelEvent(QWheelEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController10wheelEventEP11QWheelEvent(
    Abstract3DController *self,
    QWheelEvent *event) {
  self->Abstract3DController::wheelEvent(event);
}
#endif  // QT_CONFIG(wheelevent)

//  void Abstract3DController::handleAxisTitleChangedBySender(QObject
//      *sender)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController30handleAxisTitleChangedBySenderEP7QObject(
    Abstract3DController *self,
    QObject *sender) {
  self->Abstract3DController::handleAxisTitleChangedBySender(sender);
}

//  void Abstract3DController::handleAxisLabelsChangedBySender(QObject
//      *sender)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController31handleAxisLabelsChangedBySenderEP7QObject(
    Abstract3DController *self,
    QObject *sender) {
  self->Abstract3DController::handleAxisLabelsChangedBySender(sender);
}

//  void Abstract3DController::handleAxisRangeChangedBySender(QObject
//      *sender)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController30handleAxisRangeChangedBySenderEP7QObject(
    Abstract3DController *self,
    QObject *sender) {
  self->Abstract3DController::handleAxisRangeChangedBySender(sender);
}

//  void Abstract3DController::handleAxisSegmentCountChangedBySender(QObject
//      *sender)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController37handleAxisSegmentCountChangedBySenderEP7QObject(
    Abstract3DController *self,
    QObject *sender) {
  self->Abstract3DController::handleAxisSegmentCountChangedBySender(sender);
}

//  void
//      Abstract3DController::handleAxisSubSegmentCountChangedBySender(QObjec
//      t *sender)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController40handleAxisSubSegmentCountChangedBySenderEP7QObject(
    Abstract3DController *self,
    QObject *sender) {
  self->Abstract3DController::handleAxisSubSegmentCountChangedBySender(
      sender);
}

//  void Abstract3DController::handleAxisLabelFormatChangedBySender(QObject
//      *sender)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController36handleAxisLabelFormatChangedBySenderEP7QObject(
    Abstract3DController *self,
    QObject *sender) {
  self->Abstract3DController::handleAxisLabelFormatChangedBySender(sender);
}

//  void Abstract3DController::handleAxisReversedChangedBySender(QObject
//      *sender)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController33handleAxisReversedChangedBySenderEP7QObject(
    Abstract3DController *self,
    QObject *sender) {
  self->Abstract3DController::handleAxisReversedChangedBySender(sender);
}

//  void Abstract3DController::handleAxisFormatterDirtyBySender(QObject
//      *sender)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController32handleAxisFormatterDirtyBySenderEP7QObject(
    Abstract3DController *self,
    QObject *sender) {
  self->Abstract3DController::handleAxisFormatterDirtyBySender(sender);
}

//  void
//      Abstract3DController::handleAxisLabelAutoRotationChangedBySender(QObj
//      ect *sender)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController42handleAxisLabelAutoRotationChangedBySenderEP7QObject(
    Abstract3DController *self,
    QObject *sender) {
  self->Abstract3DController::handleAxisLabelAutoRotationChangedBySender(
      sender);
}

//  void
//      Abstract3DController::handleAxisTitleVisibilityChangedBySender(QObjec
//      t *sender)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController40handleAxisTitleVisibilityChangedBySenderEP7QObject(
    Abstract3DController *self,
    QObject *sender) {
  self->Abstract3DController::handleAxisTitleVisibilityChangedBySender(
      sender);
}

//  void Abstract3DController::handleAxisTitleFixedChangedBySender(QObject
//      *sender)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController35handleAxisTitleFixedChangedBySenderEP7QObject(
    Abstract3DController *self,
    QObject *sender) {
  self->Abstract3DController::handleAxisTitleFixedChangedBySender(sender);
}

//  void Abstract3DController::handleSeriesVisibilityChangedBySender(QObject
//      *sender)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController37handleSeriesVisibilityChangedBySenderEP7QObject(
    Abstract3DController *self,
    QObject *sender) {
  self->Abstract3DController::handleSeriesVisibilityChangedBySender(sender);
}

//  void Abstract3DController::handlePendingClick()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController18handlePendingClickEv(
    Abstract3DController *self) {
  self->Abstract3DController::handlePendingClick();
}

//  void Abstract3DController::handlePendingGraphPositionQuery()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController31handlePendingGraphPositionQueryEv(
    Abstract3DController *self) {
  self->Abstract3DController::handlePendingGraphPositionQuery();
}

//  QAbstract3DAxis
//      *Abstract3DController::createDefaultAxis(QAbstract3DAxis::AxisOrienta
//      tion orientation)
extern "C" Q_DECL_EXPORT
QAbstract3DAxis *ritual_own_ZN20Abstract3DController17createDefaultAxisEN15QAbstract3DAxis15AxisOrientationE(
    Abstract3DController *self,
    QAbstract3DAxis::AxisOrientation orientation) {
  return static_cast<OwnAbstract3DController *>(self)->OwnAbstract3DController::createDefaultAxis(
      orientation);
}

//  void Abstract3DController::startRecordingRemovesAndInserts()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN20Abstract3DController31startRecordingRemovesAndInsertsEv(
    Abstract3DController *self) {
  static_cast<OwnAbstract3DController *>(self)->OwnAbstract3DController::startRecordingRemovesAndInserts();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qelapsedtimer.h>

//  reads the data member Abstract3DChangeBitField
//      Abstract3DController::m_changeTracker
extern "C" Q_DECL_EXPORT
Abstract3DChangeBitField *ritual_get_20Abstract3DController15m_changeTracker(
    Abstract3DController *self) {
  return &self->m_changeTracker;
}

//  writes the data member Abstract3DChangeBitField
//      Abstract3DController::m_changeTracker
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController15m_changeTracker(
    Abstract3DController *self,
    const Abstract3DChangeBitField *value) {
  self->m_changeTracker = *value;
}

//  reads the data member ThemeManager * Abstract3DController::m_themeManager
extern "C" Q_DECL_EXPORT
ThemeManager *ritual_get_20Abstract3DController14m_themeManager(
    Abstract3DController *self) {
  return self->m_themeManager;
}

//  writes the data member ThemeManager *
//      Abstract3DController::m_themeManager
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController14m_themeManager(
    Abstract3DController *self,
    ThemeManager *value) {
  self->m_themeManager = value;
}

//  reads the data member QAbstract3DGraph::SelectionFlags
//      Abstract3DController::m_selectionMode
extern "C" Q_DECL_EXPORT
int ritual_get_20Abstract3DController15m_selectionMode(
    Abstract3DController *self) {
  return static_cast<int>(self->m_selectionMode.toInt());
}

//  writes the data member QAbstract3DGraph::SelectionFlags
//      Abstract3DController::m_selectionMode
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController15m_selectionMode(
    Abstract3DController *self,
    int value) {
  self->m_selectionMode = QFlags<QAbstract3DGraph::SelectionFlag>::fromInt(value);
}

//  reads the data member QAbstract3DGraph::ShadowQuality
//      Abstract3DController::m_shadowQuality
extern "C" Q_DECL_EXPORT
QAbstract3DGraph::ShadowQuality ritual_get_20Abstract3DController15m_shadowQuality(
    Abstract3DController *self) {
  return self->m_shadowQuality;
}

//  writes the data member QAbstract3DGraph::ShadowQuality
//      Abstract3DController::m_shadowQuality
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController15m_shadowQuality(
    Abstract3DController *self,
    QAbstract3DGraph::ShadowQuality value) {
  self->m_shadowQuality = value;
}

//  reads the data member bool Abstract3DController::m_useOrthoProjection
extern "C" Q_DECL_EXPORT
bool ritual_get_20Abstract3DController20m_useOrthoProjection(
    Abstract3DController *self) {
  return self->m_useOrthoProjection;
}

//  writes the data member bool Abstract3DController::m_useOrthoProjection
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController20m_useOrthoProjection(
    Abstract3DController *self,
    bool value) {
  self->m_useOrthoProjection = value;
}

//  reads the data member qreal Abstract3DController::m_aspectRatio
extern "C" Q_DECL_EXPORT
qreal ritual_get_20Abstract3DController13m_aspectRatio(
    Abstract3DController *self) {
  return self->m_aspectRatio;
}

//  writes the data member qreal Abstract3DController::m_aspectRatio
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController13m_aspectRatio(
    Abstract3DController *self,
    qreal value) {
  self->m_aspectRatio = value;
}

//  reads the data member qreal Abstract3DController::m_horizontalAspectRatio
extern "C" Q_DECL_EXPORT
qreal ritual_get_20Abstract3DController23m_horizontalAspectRatio(
    Abstract3DController *self) {
  return self->m_horizontalAspectRatio;
}

//  writes the data member qreal
//      Abstract3DController::m_horizontalAspectRatio
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController23m_horizontalAspectRatio(
    Abstract3DController *self,
    qreal value) {
  self->m_horizontalAspectRatio = value;
}

//  reads the data member QAbstract3DGraph::OptimizationHints
//      Abstract3DController::m_optimizationHints
extern "C" Q_DECL_EXPORT
int ritual_get_20Abstract3DController19m_optimizationHints(
    Abstract3DController *self) {
  return static_cast<int>(self->m_optimizationHints.toInt());
}

//  writes the data member QAbstract3DGraph::OptimizationHints
//      Abstract3DController::m_optimizationHints
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController19m_optimizationHints(
    Abstract3DController *self,
    int value) {
  self->m_optimizationHints = QFlags<QAbstract3DGraph::OptimizationHint>::fromInt(value);
}

//  reads the data member bool Abstract3DController::m_reflectionEnabled
extern "C" Q_DECL_EXPORT
bool ritual_get_20Abstract3DController19m_reflectionEnabled(
    Abstract3DController *self) {
  return self->m_reflectionEnabled;
}

//  writes the data member bool Abstract3DController::m_reflectionEnabled
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController19m_reflectionEnabled(
    Abstract3DController *self,
    bool value) {
  self->m_reflectionEnabled = value;
}

//  reads the data member qreal Abstract3DController::m_reflectivity
extern "C" Q_DECL_EXPORT
qreal ritual_get_20Abstract3DController14m_reflectivity(
    Abstract3DController *self) {
  return self->m_reflectivity;
}

//  writes the data member qreal Abstract3DController::m_reflectivity
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController14m_reflectivity(
    Abstract3DController *self,
    qreal value) {
  self->m_reflectivity = value;
}

//  reads the data member QLocale Abstract3DController::m_locale
extern "C" Q_DECL_EXPORT
QLocale *ritual_get_20Abstract3DController8m_locale(
    Abstract3DController *self) {
  return &self->m_locale;
}

//  writes the data member QLocale Abstract3DController::m_locale
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController8m_locale(
    Abstract3DController *self,
    const QLocale *value) {
  self->m_locale = *value;
}

//  reads the data member QVector3D
//      Abstract3DController::m_queriedGraphPosition
extern "C" Q_DECL_EXPORT
QVector3D *ritual_get_20Abstract3DController22m_queriedGraphPosition(
    Abstract3DController *self) {
  return &self->m_queriedGraphPosition;
}

//  writes the data member QVector3D
//      Abstract3DController::m_queriedGraphPosition
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController22m_queriedGraphPosition(
    Abstract3DController *self,
    const QVector3D *value) {
  self->m_queriedGraphPosition = *value;
}

//  reads the data member Q3DScene * Abstract3DController::m_scene
extern "C" Q_DECL_EXPORT
Q3DScene *ritual_get_20Abstract3DController7m_scene(
    Abstract3DController *self) {
  return self->m_scene;
}

//  writes the data member Q3DScene * Abstract3DController::m_scene
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController7m_scene(
    Abstract3DController *self,
    Q3DScene *value) {
  self->m_scene = value;
}

//  reads the data member QList<QAbstract3DInputHandler *>
//      Abstract3DController::m_inputHandlers
extern "C" Q_DECL_EXPORT
QList<QAbstract3DInputHandler *> *ritual_get_20Abstract3DController15m_inputHandlers(
    Abstract3DController *self) {
  return &self->m_inputHandlers;
}

//  writes the data member QList<QAbstract3DInputHandler *>
//      Abstract3DController::m_inputHandlers
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController15m_inputHandlers(
    Abstract3DController *self,
    const QList<QAbstract3DInputHandler *> *value) {
  self->m_inputHandlers = *value;
}

//  reads the data member QAbstract3DInputHandler *
//      Abstract3DController::m_activeInputHandler
extern "C" Q_DECL_EXPORT
QAbstract3DInputHandler *ritual_get_20Abstract3DController20m_activeInputHandler(
    Abstract3DController *self) {
  return self->m_activeInputHandler;
}

//  writes the data member QAbstract3DInputHandler *
//      Abstract3DController::m_activeInputHandler
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController20m_activeInputHandler(
    Abstract3DController *self,
    QAbstract3DInputHandler *value) {
  self->m_activeInputHandler = value;
}

//  reads the data member QAbstract3DAxis * Abstract3DController::m_axisX
extern "C" Q_DECL_EXPORT
QAbstract3DAxis *ritual_get_20Abstract3DController7m_axisX(
    Abstract3DController *self) {
  return self->m_axisX;
}

//  writes the data member QAbstract3DAxis * Abstract3DController::m_axisX
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController7m_axisX(
    Abstract3DController *self,
    QAbstract3DAxis *value) {
  self->m_axisX = value;
}

//  reads the data member QAbstract3DAxis * Abstract3DController::m_axisY
extern "C" Q_DECL_EXPORT
QAbstract3DAxis *ritual_get_20Abstract3DController7m_axisY(
    Abstract3DController *self) {
  return self->m_axisY;
}

//  writes the data member QAbstract3DAxis * Abstract3DController::m_axisY
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController7m_axisY(
    Abstract3DController *self,
    QAbstract3DAxis *value) {
  self->m_axisY = value;
}

//  reads the data member QAbstract3DAxis * Abstract3DController::m_axisZ
extern "C" Q_DECL_EXPORT
QAbstract3DAxis *ritual_get_20Abstract3DController7m_axisZ(
    Abstract3DController *self) {
  return self->m_axisZ;
}

//  writes the data member QAbstract3DAxis * Abstract3DController::m_axisZ
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController7m_axisZ(
    Abstract3DController *self,
    QAbstract3DAxis *value) {
  self->m_axisZ = value;
}

//  reads the data member QList<QAbstract3DAxis *>
//      Abstract3DController::m_axes
extern "C" Q_DECL_EXPORT
QList<QAbstract3DAxis *> *ritual_get_20Abstract3DController6m_axes(
    Abstract3DController *self) {
  return &self->m_axes;
}

//  writes the data member QList<QAbstract3DAxis *>
//      Abstract3DController::m_axes
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController6m_axes(
    Abstract3DController *self,
    const QList<QAbstract3DAxis *> *value) {
  self->m_axes = *value;
}

//  reads the data member Abstract3DRenderer *
//      Abstract3DController::m_renderer
extern "C" Q_DECL_EXPORT
Abstract3DRenderer *ritual_get_20Abstract3DController10m_renderer(
    Abstract3DController *self) {
  return self->m_renderer;
}

//  writes the data member Abstract3DRenderer *
//      Abstract3DController::m_renderer
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController10m_renderer(
    Abstract3DController *self,
    Abstract3DRenderer *value) {
  self->m_renderer = value;
}

//  reads the data member bool Abstract3DController::m_isDataDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_20Abstract3DController13m_isDataDirty(
    Abstract3DController *self) {
  return self->m_isDataDirty;
}

//  writes the data member bool Abstract3DController::m_isDataDirty
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController13m_isDataDirty(
    Abstract3DController *self,
    bool value) {
  self->m_isDataDirty = value;
}

//  reads the data member bool Abstract3DController::m_isCustomDataDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_20Abstract3DController19m_isCustomDataDirty(
    Abstract3DController *self) {
  return self->m_isCustomDataDirty;
}

//  writes the data member bool Abstract3DController::m_isCustomDataDirty
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController19m_isCustomDataDirty(
    Abstract3DController *self,
    bool value) {
  self->m_isCustomDataDirty = value;
}

//  reads the data member bool Abstract3DController::m_isCustomItemDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_20Abstract3DController19m_isCustomItemDirty(
    Abstract3DController *self) {
  return self->m_isCustomItemDirty;
}

//  writes the data member bool Abstract3DController::m_isCustomItemDirty
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController19m_isCustomItemDirty(
    Abstract3DController *self,
    bool value) {
  self->m_isCustomItemDirty = value;
}

//  reads the data member bool Abstract3DController::m_isSeriesVisualsDirty
extern "C" Q_DECL_EXPORT
bool ritual_get_20Abstract3DController22m_isSeriesVisualsDirty(
    Abstract3DController *self) {
  return self->m_isSeriesVisualsDirty;
}

//  writes the data member bool Abstract3DController::m_isSeriesVisualsDirty
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController22m_isSeriesVisualsDirty(
    Abstract3DController *self,
    bool value) {
  self->m_isSeriesVisualsDirty = value;
}

//  reads the data member bool Abstract3DController::m_renderPending
extern "C" Q_DECL_EXPORT
bool ritual_get_20Abstract3DController15m_renderPending(
    Abstract3DController *self) {
  return self->m_renderPending;
}

//  writes the data member bool Abstract3DController::m_renderPending
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController15m_renderPending(
    Abstract3DController *self,
    bool value) {
  self->m_renderPending = value;
}

//  reads the data member bool Abstract3DController::m_isPolar
extern "C" Q_DECL_EXPORT
bool ritual_get_20Abstract3DController9m_isPolar(
    Abstract3DController *self) {
  return self->m_isPolar;
}

//  writes the data member bool Abstract3DController::m_isPolar
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController9m_isPolar(
    Abstract3DController *self,
    bool value) {
  self->m_isPolar = value;
}

//  reads the data member float Abstract3DController::m_radialLabelOffset
extern "C" Q_DECL_EXPORT
float ritual_get_20Abstract3DController19m_radialLabelOffset(
    Abstract3DController *self) {
  return self->m_radialLabelOffset;
}

//  writes the data member float Abstract3DController::m_radialLabelOffset
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController19m_radialLabelOffset(
    Abstract3DController *self,
    float value) {
  self->m_radialLabelOffset = value;
}

//  reads the data member QList<QAbstract3DSeries *>
//      Abstract3DController::m_seriesList
extern "C" Q_DECL_EXPORT
QList<QAbstract3DSeries *> *ritual_get_20Abstract3DController12m_seriesList(
    Abstract3DController *self) {
  return &self->m_seriesList;
}

//  writes the data member QList<QAbstract3DSeries *>
//      Abstract3DController::m_seriesList
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController12m_seriesList(
    Abstract3DController *self,
    const QList<QAbstract3DSeries *> *value) {
  self->m_seriesList = *value;
}

//  reads the data member bool Abstract3DController::m_measureFps
extern "C" Q_DECL_EXPORT
bool ritual_get_20Abstract3DController12m_measureFps(
    Abstract3DController *self) {
  return self->m_measureFps;
}

//  writes the data member bool Abstract3DController::m_measureFps
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController12m_measureFps(
    Abstract3DController *self,
    bool value) {
  self->m_measureFps = value;
}

//  reads the data member QElapsedTimer Abstract3DController::m_frameTimer
extern "C" Q_DECL_EXPORT
QElapsedTimer *ritual_get_20Abstract3DController12m_frameTimer(
    Abstract3DController *self) {
  return &self->m_frameTimer;
}

//  writes the data member QElapsedTimer Abstract3DController::m_frameTimer
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController12m_frameTimer(
    Abstract3DController *self,
    const QElapsedTimer *value) {
  self->m_frameTimer = *value;
}

//  reads the data member int Abstract3DController::m_numFrames
extern "C" Q_DECL_EXPORT
int ritual_get_20Abstract3DController11m_numFrames(
    Abstract3DController *self) {
  return self->m_numFrames;
}

//  writes the data member int Abstract3DController::m_numFrames
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController11m_numFrames(
    Abstract3DController *self,
    int value) {
  self->m_numFrames = value;
}

//  reads the data member qreal Abstract3DController::m_currentFps
extern "C" Q_DECL_EXPORT
qreal ritual_get_20Abstract3DController12m_currentFps(
    Abstract3DController *self) {
  return self->m_currentFps;
}

//  writes the data member qreal Abstract3DController::m_currentFps
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController12m_currentFps(
    Abstract3DController *self,
    qreal value) {
  self->m_currentFps = value;
}

//  reads the data member QList<QAbstract3DSeries *>
//      Abstract3DController::m_changedSeriesList
extern "C" Q_DECL_EXPORT
QList<QAbstract3DSeries *> *ritual_get_20Abstract3DController19m_changedSeriesList(
    Abstract3DController *self) {
  return &self->m_changedSeriesList;
}

//  writes the data member QList<QAbstract3DSeries *>
//      Abstract3DController::m_changedSeriesList
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController19m_changedSeriesList(
    Abstract3DController *self,
    const QList<QAbstract3DSeries *> *value) {
  self->m_changedSeriesList = *value;
}

//  reads the data member QList<QCustom3DItem *>
//      Abstract3DController::m_customItems
extern "C" Q_DECL_EXPORT
QList<QCustom3DItem *> *ritual_get_20Abstract3DController13m_customItems(
    Abstract3DController *self) {
  return &self->m_customItems;
}

//  writes the data member QList<QCustom3DItem *>
//      Abstract3DController::m_customItems
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController13m_customItems(
    Abstract3DController *self,
    const QList<QCustom3DItem *> *value) {
  self->m_customItems = *value;
}

//  reads the data member QAbstract3DGraph::ElementType
//      Abstract3DController::m_clickedType
extern "C" Q_DECL_EXPORT
QAbstract3DGraph::ElementType ritual_get_20Abstract3DController13m_clickedType(
    Abstract3DController *self) {
  return self->m_clickedType;
}

//  writes the data member QAbstract3DGraph::ElementType
//      Abstract3DController::m_clickedType
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController13m_clickedType(
    Abstract3DController *self,
    QAbstract3DGraph::ElementType value) {
  self->m_clickedType = value;
}

//  reads the data member int Abstract3DController::m_selectedLabelIndex
extern "C" Q_DECL_EXPORT
int ritual_get_20Abstract3DController20m_selectedLabelIndex(
    Abstract3DController *self) {
  return self->m_selectedLabelIndex;
}

//  writes the data member int Abstract3DController::m_selectedLabelIndex
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController20m_selectedLabelIndex(
    Abstract3DController *self,
    int value) {
  self->m_selectedLabelIndex = value;
}

//  reads the data member int Abstract3DController::m_selectedCustomItemIndex
extern "C" Q_DECL_EXPORT
int ritual_get_20Abstract3DController25m_selectedCustomItemIndex(
    Abstract3DController *self) {
  return self->m_selectedCustomItemIndex;
}

//  writes the data member int
//      Abstract3DController::m_selectedCustomItemIndex
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController25m_selectedCustomItemIndex(
    Abstract3DController *self,
    int value) {
  self->m_selectedCustomItemIndex = value;
}

//  reads the data member qreal Abstract3DController::m_margin
extern "C" Q_DECL_EXPORT
qreal ritual_get_20Abstract3DController8m_margin(
    Abstract3DController *self) {
  return self->m_margin;
}

//  writes the data member qreal Abstract3DController::m_margin
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController8m_margin(
    Abstract3DController *self,
    qreal value) {
  self->m_margin = value;
}

//  reads the data member AbstractDeclarativeInterface *
//      Abstract3DController::m_qml
extern "C" Q_DECL_EXPORT
AbstractDeclarativeInterface *ritual_get_20Abstract3DController5m_qml(
    Abstract3DController *self) {
  return self->m_qml;
}

//  writes the data member AbstractDeclarativeInterface *
//      Abstract3DController::m_qml
extern "C" Q_DECL_EXPORT
void ritual_set_20Abstract3DController5m_qml(
    Abstract3DController *self,
    AbstractDeclarativeInterface *value) {
  self->m_qml = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QAbstract3DAxis *> Abstract3DController::axes() const
extern "C" Q_DECL_EXPORT
QList<QAbstract3DAxis *> *ritual_own_ZNK20Abstract3DController4axesEv(
    const Abstract3DController *self) {
  return new QList<QAbstract3DAxis *>(self->Abstract3DController::axes());
}

//  QList<QAbstract3DInputHandler *> Abstract3DController::inputHandlers()
//      const
extern "C" Q_DECL_EXPORT
QList<QAbstract3DInputHandler *> *ritual_own_ZNK20Abstract3DController13inputHandlersEv(
    const Abstract3DController *self) {
  return new QList<QAbstract3DInputHandler *>(
      self->Abstract3DController::inputHandlers());
}

//  QList<Q3DTheme *> Abstract3DController::themes() const
extern "C" Q_DECL_EXPORT
QList<Q3DTheme *> *ritual_own_ZNK20Abstract3DController6themesEv(
    const Abstract3DController *self) {
  return new QList<Q3DTheme *>(self->Abstract3DController::themes());
}
