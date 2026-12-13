//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qstylehints.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qstylehints.h>
#include <QtCore/qstring.h>
#include <QtCore/qchar.h>
#include <QtCore/qmetaobject.h>
#include <cstring>

//  A QStyleHints that Python can take functions over in. Every QStyleHints
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQStyleHintsCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQStyleHintsCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQStyleHintsCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQStyleHintsCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQStyleHintsCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQStyleHintsCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQStyleHintsCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQStyleHints : public QStyleHints {
public:
  using QStyleHints::QStyleHints;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQStyleHintsCall0 cuteCall = reinterpret_cast<CuteQStyleHintsCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQStyleHintsCall1 cuteCall = reinterpret_cast<CuteQStyleHintsCall1>(taken[1]);
      bool cuteGiven = cuteCall(this, watched, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQStyleHintsCall2 cuteCall = reinterpret_cast<CuteQStyleHintsCall2>(taken[2]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQStyleHintsCall3 cuteCall = reinterpret_cast<CuteQStyleHintsCall3>(taken[3]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQStyleHintsCall4 cuteCall = reinterpret_cast<CuteQStyleHintsCall4>(taken[4]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQStyleHintsCall5 cuteCall = reinterpret_cast<CuteQStyleHintsCall5>(taken[5]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQStyleHintsCall6 cuteCall = reinterpret_cast<CuteQStyleHintsCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QStyleHints::metaObject();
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
    return QStyleHints::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QStyleHints::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK11QStyleHints10metaObjectEv(
    const QStyleHints *self) {
  return self->metaObject();
}

//  void *QStyleHints::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN11QStyleHints11qt_metacastEPKc(
    QStyleHints *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QStyleHints::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN11QStyleHints11qt_metacallEN11QMetaObject4CallEiPPv(
    QStyleHints *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QStyleHints::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN11QStyleHints2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QStyleHints::tr(s, c, n));
}

//  void QStyleHints::setMouseDoubleClickInterval(int
//      mouseDoubleClickInterval)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QStyleHints27setMouseDoubleClickIntervalEi(
    QStyleHints *self,
    int mouseDoubleClickInterval) {
  self->setMouseDoubleClickInterval(mouseDoubleClickInterval);
}

//  int QStyleHints::mouseDoubleClickInterval() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QStyleHints24mouseDoubleClickIntervalEv(
    const QStyleHints *self) {
  return self->mouseDoubleClickInterval();
}

//  int QStyleHints::mouseDoubleClickDistance() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QStyleHints24mouseDoubleClickDistanceEv(
    const QStyleHints *self) {
  return self->mouseDoubleClickDistance();
}

//  int QStyleHints::touchDoubleTapDistance() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QStyleHints22touchDoubleTapDistanceEv(
    const QStyleHints *self) {
  return self->touchDoubleTapDistance();
}

//  void QStyleHints::setMousePressAndHoldInterval(int
//      mousePressAndHoldInterval)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QStyleHints28setMousePressAndHoldIntervalEi(
    QStyleHints *self,
    int mousePressAndHoldInterval) {
  self->setMousePressAndHoldInterval(mousePressAndHoldInterval);
}

//  int QStyleHints::mousePressAndHoldInterval() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QStyleHints25mousePressAndHoldIntervalEv(
    const QStyleHints *self) {
  return self->mousePressAndHoldInterval();
}

//  void QStyleHints::setStartDragDistance(int startDragDistance)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QStyleHints20setStartDragDistanceEi(
    QStyleHints *self,
    int startDragDistance) {
  self->setStartDragDistance(startDragDistance);
}

//  int QStyleHints::startDragDistance() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QStyleHints17startDragDistanceEv(const QStyleHints *self) {
  return self->startDragDistance();
}

//  void QStyleHints::setStartDragTime(int startDragTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QStyleHints16setStartDragTimeEi(
    QStyleHints *self,
    int startDragTime) {
  self->setStartDragTime(startDragTime);
}

//  int QStyleHints::startDragTime() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QStyleHints13startDragTimeEv(const QStyleHints *self) {
  return self->startDragTime();
}

//  int QStyleHints::startDragVelocity() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QStyleHints17startDragVelocityEv(const QStyleHints *self) {
  return self->startDragVelocity();
}

//  void QStyleHints::setKeyboardInputInterval(int keyboardInputInterval)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QStyleHints24setKeyboardInputIntervalEi(
    QStyleHints *self,
    int keyboardInputInterval) {
  self->setKeyboardInputInterval(keyboardInputInterval);
}

//  int QStyleHints::keyboardInputInterval() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QStyleHints21keyboardInputIntervalEv(
    const QStyleHints *self) {
  return self->keyboardInputInterval();
}

#if QT_DEPRECATED_SINCE(6, 5)
//  int QStyleHints::keyboardAutoRepeatRate() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QStyleHints22keyboardAutoRepeatRateEv(
    const QStyleHints *self) {
  return self->keyboardAutoRepeatRate();
}
#endif  // QT_DEPRECATED_SINCE(6, 5)

//  qreal QStyleHints::keyboardAutoRepeatRateF() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK11QStyleHints23keyboardAutoRepeatRateFEv(
    const QStyleHints *self) {
  return self->keyboardAutoRepeatRateF();
}

//  void QStyleHints::setCursorFlashTime(int cursorFlashTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QStyleHints18setCursorFlashTimeEi(
    QStyleHints *self,
    int cursorFlashTime) {
  self->setCursorFlashTime(cursorFlashTime);
}

//  int QStyleHints::cursorFlashTime() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QStyleHints15cursorFlashTimeEv(const QStyleHints *self) {
  return self->cursorFlashTime();
}

//  bool QStyleHints::showIsFullScreen() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QStyleHints16showIsFullScreenEv(const QStyleHints *self) {
  return self->showIsFullScreen();
}

//  bool QStyleHints::showIsMaximized() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QStyleHints15showIsMaximizedEv(const QStyleHints *self) {
  return self->showIsMaximized();
}

//  bool QStyleHints::showShortcutsInContextMenus() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QStyleHints27showShortcutsInContextMenusEv(
    const QStyleHints *self) {
  return self->showShortcutsInContextMenus();
}

//  void QStyleHints::setShowShortcutsInContextMenus(bool
//      showShortcutsInContextMenus)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QStyleHints30setShowShortcutsInContextMenusEb(
    QStyleHints *self,
    bool showShortcutsInContextMenus) {
  self->setShowShortcutsInContextMenus(showShortcutsInContextMenus);
}

//  Qt::ContextMenuTrigger QStyleHints::contextMenuTrigger() const
extern "C" Q_DECL_EXPORT
Qt::ContextMenuTrigger ritual_ZNK11QStyleHints18contextMenuTriggerEv(
    const QStyleHints *self) {
  return self->contextMenuTrigger();
}

//  void QStyleHints::setContextMenuTrigger(Qt::ContextMenuTrigger
//      contextMenuTrigger)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QStyleHints21setContextMenuTriggerEN2Qt18ContextMenuTriggerE(
    QStyleHints *self,
    Qt::ContextMenuTrigger contextMenuTrigger) {
  self->setContextMenuTrigger(contextMenuTrigger);
}

//  bool QStyleHints::menuSelectionWraps() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QStyleHints18menuSelectionWrapsEv(const QStyleHints *self) {
  return self->menuSelectionWraps();
}

//  int QStyleHints::passwordMaskDelay() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QStyleHints17passwordMaskDelayEv(const QStyleHints *self) {
  return self->passwordMaskDelay();
}

//  QChar QStyleHints::passwordMaskCharacter() const
extern "C" Q_DECL_EXPORT
QChar *ritual_ZNK11QStyleHints21passwordMaskCharacterEv(
    const QStyleHints *self) {
  return new QChar(self->passwordMaskCharacter());
}

//  qreal QStyleHints::fontSmoothingGamma() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK11QStyleHints18fontSmoothingGammaEv(
    const QStyleHints *self) {
  return self->fontSmoothingGamma();
}

//  bool QStyleHints::useRtlExtensions() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QStyleHints16useRtlExtensionsEv(const QStyleHints *self) {
  return self->useRtlExtensions();
}

//  bool QStyleHints::setFocusOnTouchRelease() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QStyleHints22setFocusOnTouchReleaseEv(
    const QStyleHints *self) {
  return self->setFocusOnTouchRelease();
}

//  Qt::TabFocusBehavior QStyleHints::tabFocusBehavior() const
extern "C" Q_DECL_EXPORT
Qt::TabFocusBehavior ritual_ZNK11QStyleHints16tabFocusBehaviorEv(
    const QStyleHints *self) {
  return self->tabFocusBehavior();
}

//  void QStyleHints::setTabFocusBehavior(Qt::TabFocusBehavior
//      tabFocusBehavior)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QStyleHints19setTabFocusBehaviorEN2Qt16TabFocusBehaviorE(
    QStyleHints *self,
    Qt::TabFocusBehavior tabFocusBehavior) {
  self->setTabFocusBehavior(tabFocusBehavior);
}

//  bool QStyleHints::singleClickActivation() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QStyleHints21singleClickActivationEv(
    const QStyleHints *self) {
  return self->singleClickActivation();
}

//  bool QStyleHints::useHoverEffects() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QStyleHints15useHoverEffectsEv(const QStyleHints *self) {
  return self->useHoverEffects();
}

//  void QStyleHints::setUseHoverEffects(bool useHoverEffects)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QStyleHints18setUseHoverEffectsEb(
    QStyleHints *self,
    bool useHoverEffects) {
  self->setUseHoverEffects(useHoverEffects);
}

//  int QStyleHints::wheelScrollLines() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QStyleHints16wheelScrollLinesEv(const QStyleHints *self) {
  return self->wheelScrollLines();
}

//  void QStyleHints::setWheelScrollLines(int scrollLines)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QStyleHints19setWheelScrollLinesEi(
    QStyleHints *self,
    int scrollLines) {
  self->setWheelScrollLines(scrollLines);
}

//  void QStyleHints::setMouseQuickSelectionThreshold(int threshold)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QStyleHints31setMouseQuickSelectionThresholdEi(
    QStyleHints *self,
    int threshold) {
  self->setMouseQuickSelectionThreshold(threshold);
}

//  int QStyleHints::mouseQuickSelectionThreshold() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QStyleHints28mouseQuickSelectionThresholdEv(
    const QStyleHints *self) {
  return self->mouseQuickSelectionThreshold();
}

//  Qt::ColorScheme QStyleHints::colorScheme() const
extern "C" Q_DECL_EXPORT
Qt::ColorScheme ritual_ZNK11QStyleHints11colorSchemeEv(
    const QStyleHints *self) {
  return self->colorScheme();
}

//  void QStyleHints::setColorScheme(Qt::ColorScheme scheme)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QStyleHints14setColorSchemeEN2Qt11ColorSchemeE(
    QStyleHints *self,
    Qt::ColorScheme scheme) {
  self->setColorScheme(scheme);
}

//  void QStyleHints::unsetColorScheme()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QStyleHints16unsetColorSchemeEv(QStyleHints *self) {
  self->unsetColorScheme();
}

//  const QAccessibilityHints *QStyleHints::accessibility() const
extern "C" Q_DECL_EXPORT
const QAccessibilityHints *ritual_ZNK11QStyleHints13accessibilityEv(
    const QStyleHints *self) {
  return self->accessibility();
}

//  std::chrono::milliseconds QStyleHints::toolTipWakeUpDelay() const
extern "C" Q_DECL_EXPORT
long long ritual_ZNK11QStyleHints18toolTipWakeUpDelayEv(
    const QStyleHints *self) {
  return static_cast<long long>(self->toolTipWakeUpDelay().count());
}

//  void QStyleHints::setToolTipWakeUpDelay(std::chrono::milliseconds
//      toolTipWakeUpDelay)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QStyleHints21setToolTipWakeUpDelayENSt6chrono8durationIlSt5ratioILl1ELl1000EEEE(
    QStyleHints *self,
    long long toolTipWakeUpDelay) {
  self->setToolTipWakeUpDelay(std::chrono::milliseconds(toolTipWakeUpDelay));
}

//  int QStyleHints::toolTipWakeUpDelayAsMSec() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QStyleHints24toolTipWakeUpDelayAsMSecEv(
    const QStyleHints *self) {
  return self->toolTipWakeUpDelayAsMSec();
}

//  void QStyleHints::cursorFlashTimeChanged(int cursorFlashTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QStyleHints22cursorFlashTimeChangedEi(
    QStyleHints *self,
    int cursorFlashTime) {
  self->cursorFlashTimeChanged(cursorFlashTime);
}

//  void QStyleHints::keyboardInputIntervalChanged(int keyboardInputInterval)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QStyleHints28keyboardInputIntervalChangedEi(
    QStyleHints *self,
    int keyboardInputInterval) {
  self->keyboardInputIntervalChanged(keyboardInputInterval);
}

//  void QStyleHints::mouseDoubleClickIntervalChanged(int
//      mouseDoubleClickInterval)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QStyleHints31mouseDoubleClickIntervalChangedEi(
    QStyleHints *self,
    int mouseDoubleClickInterval) {
  self->mouseDoubleClickIntervalChanged(mouseDoubleClickInterval);
}

//  void QStyleHints::mousePressAndHoldIntervalChanged(int
//      mousePressAndHoldInterval)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QStyleHints32mousePressAndHoldIntervalChangedEi(
    QStyleHints *self,
    int mousePressAndHoldInterval) {
  self->mousePressAndHoldIntervalChanged(mousePressAndHoldInterval);
}

//  void QStyleHints::startDragDistanceChanged(int startDragDistance)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QStyleHints24startDragDistanceChangedEi(
    QStyleHints *self,
    int startDragDistance) {
  self->startDragDistanceChanged(startDragDistance);
}

//  void QStyleHints::startDragTimeChanged(int startDragTime)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QStyleHints20startDragTimeChangedEi(
    QStyleHints *self,
    int startDragTime) {
  self->startDragTimeChanged(startDragTime);
}

//  void QStyleHints::tabFocusBehaviorChanged(Qt::TabFocusBehavior
//      tabFocusBehavior)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QStyleHints23tabFocusBehaviorChangedEN2Qt16TabFocusBehaviorE(
    QStyleHints *self,
    Qt::TabFocusBehavior tabFocusBehavior) {
  self->tabFocusBehaviorChanged(tabFocusBehavior);
}

//  void QStyleHints::useHoverEffectsChanged(bool useHoverEffects)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QStyleHints22useHoverEffectsChangedEb(
    QStyleHints *self,
    bool useHoverEffects) {
  self->useHoverEffectsChanged(useHoverEffects);
}

//  void QStyleHints::showShortcutsInContextMenusChanged(bool a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QStyleHints34showShortcutsInContextMenusChangedEb(
    QStyleHints *self,
    bool a0) {
  self->showShortcutsInContextMenusChanged(a0);
}

//  void QStyleHints::contextMenuTriggerChanged(Qt::ContextMenuTrigger
//      contextMenuTrigger)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QStyleHints25contextMenuTriggerChangedEN2Qt18ContextMenuTriggerE(
    QStyleHints *self,
    Qt::ContextMenuTrigger contextMenuTrigger) {
  self->contextMenuTriggerChanged(contextMenuTrigger);
}

//  void QStyleHints::wheelScrollLinesChanged(int scrollLines)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QStyleHints23wheelScrollLinesChangedEi(
    QStyleHints *self,
    int scrollLines) {
  self->wheelScrollLinesChanged(scrollLines);
}

//  void QStyleHints::mouseQuickSelectionThresholdChanged(int threshold)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QStyleHints35mouseQuickSelectionThresholdChangedEi(
    QStyleHints *self,
    int threshold) {
  self->mouseQuickSelectionThresholdChanged(threshold);
}

//  void QStyleHints::colorSchemeChanged(Qt::ColorScheme colorScheme)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QStyleHints18colorSchemeChangedEN2Qt11ColorSchemeE(
    QStyleHints *self,
    Qt::ColorScheme colorScheme) {
  self->colorSchemeChanged(colorScheme);
}

//  void QStyleHints::toolTipWakeUpDelayChanged(std::chrono::milliseconds
//      toolTipWakeUpDelay)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QStyleHints25toolTipWakeUpDelayChangedENSt6chrono8durationIlSt5ratioILl1ELl1000EEEE(
    QStyleHints *self,
    long long toolTipWakeUpDelay) {
  self->toolTipWakeUpDelayChanged(
      std::chrono::milliseconds(toolTipWakeUpDelay));
}

//  void QStyleHints::toolTipWakeUpDelayAsMSecChanged(int toolTipWakeUpDelay)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QStyleHints31toolTipWakeUpDelayAsMSecChangedEi(
    QStyleHints *self,
    int toolTipWakeUpDelay) {
  self->toolTipWakeUpDelayAsMSecChanged(toolTipWakeUpDelay);
}

//  a Python function taken by a CuteQStyleHints, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QStyleHints(
    QStyleHints *self,
    const char *key,
    void *call) {
  return static_cast<CuteQStyleHints *>(self)->take(key, call);
}

//  the method list moc wrote for QStyleHints, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QStyleHints() {
  return &QStyleHints::staticMetaObject;
}
