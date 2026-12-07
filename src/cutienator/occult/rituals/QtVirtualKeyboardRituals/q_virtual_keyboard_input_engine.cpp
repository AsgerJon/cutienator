//  Written by dev_tooling.RitualGenerator from the records of
//  QtVirtualKeyboard/qvirtualkeyboardinputengine.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtVirtualKeyboard/QtVirtualKeyboard>
#include <QtVirtualKeyboard/qvirtualkeyboardinputengine.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>
#include <QtCore/QList>

//  Only a class built on QVirtualKeyboardInputEngine may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQVirtualKeyboardInputEngine : QVirtualKeyboardInputEngine {
  using QVirtualKeyboardInputEngine::timerEvent;
};

//  A QVirtualKeyboardInputEngine that Python can take functions over in. Every QVirtualKeyboardInputEngine
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVirtualKeyboardInputEngineCall0)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQVirtualKeyboardInputEngineCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQVirtualKeyboardInputEngineCall2)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVirtualKeyboardInputEngineCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVirtualKeyboardInputEngineCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVirtualKeyboardInputEngineCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQVirtualKeyboardInputEngineCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQVirtualKeyboardInputEngine : public QVirtualKeyboardInputEngine {
public:
  using QVirtualKeyboardInputEngine::QVirtualKeyboardInputEngine;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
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
  //  void QVirtualKeyboardInputEngine::timerEvent(QTimerEvent *timerEvent)
  void timerEvent(QTimerEvent *timerEvent) override {
    if (taken[0]) {
      int handled = 0;
      CuteQVirtualKeyboardInputEngineCall0 call = reinterpret_cast<CuteQVirtualKeyboardInputEngineCall0>(taken[0]);
      call(this, timerEvent, &handled);
      if (handled) return;
    }
    QVirtualKeyboardInputEngine::timerEvent(timerEvent);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQVirtualKeyboardInputEngineCall1 call = reinterpret_cast<CuteQVirtualKeyboardInputEngineCall1>(taken[1]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQVirtualKeyboardInputEngineCall2 call = reinterpret_cast<CuteQVirtualKeyboardInputEngineCall2>(taken[2]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQVirtualKeyboardInputEngineCall3 call = reinterpret_cast<CuteQVirtualKeyboardInputEngineCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQVirtualKeyboardInputEngineCall4 call = reinterpret_cast<CuteQVirtualKeyboardInputEngineCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteQVirtualKeyboardInputEngineCall5 call = reinterpret_cast<CuteQVirtualKeyboardInputEngineCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQVirtualKeyboardInputEngineCall6 call = reinterpret_cast<CuteQVirtualKeyboardInputEngineCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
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
    return cuteClassMeta ? cuteClassMeta : QVirtualKeyboardInputEngine::metaObject();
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
    return QVirtualKeyboardInputEngine::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QVirtualKeyboardInputEngine::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK27QVirtualKeyboardInputEngine10metaObjectEv(
    const QVirtualKeyboardInputEngine *self) {
  return self->metaObject();
}

//  void *QVirtualKeyboardInputEngine::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN27QVirtualKeyboardInputEngine11qt_metacastEPKc(
    QVirtualKeyboardInputEngine *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QVirtualKeyboardInputEngine::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN27QVirtualKeyboardInputEngine11qt_metacallEN11QMetaObject4CallEiPPv(
    QVirtualKeyboardInputEngine *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QVirtualKeyboardInputEngine::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN27QVirtualKeyboardInputEngine2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QVirtualKeyboardInputEngine::tr(s, c, n));
}

//  QVirtualKeyboardInputEnginePrivate *QVirtualKeyboardInputEngine::d_func()
extern "C" Q_DECL_EXPORT
QVirtualKeyboardInputEnginePrivate *ritual_ZN27QVirtualKeyboardInputEngine6d_funcEv(
    QVirtualKeyboardInputEngine *self) {
  return self->d_func();
}

//  const QVirtualKeyboardInputEnginePrivate
//      *QVirtualKeyboardInputEngine::d_func() const
extern "C" Q_DECL_EXPORT
const QVirtualKeyboardInputEnginePrivate *ritual_ZNK27QVirtualKeyboardInputEngine6d_funcEv(
    const QVirtualKeyboardInputEngine *self) {
  return self->d_func();
}

//  void QVirtualKeyboardInputEngine::qt_qmlMarker_uncreatable()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QVirtualKeyboardInputEngine24qt_qmlMarker_uncreatableEv(
    QVirtualKeyboardInputEngine *self) {
  self->qt_qmlMarker_uncreatable();
}

//  QVirtualKeyboardInputEngine::QVirtualKeyboardInputEngine(QVirtualKeyboard
//      InputContext *parent)
extern "C" Q_DECL_EXPORT
QVirtualKeyboardInputEngine *ritual_ZN27QVirtualKeyboardInputEngineC1EP28QVirtualKeyboardInputContext(
    QVirtualKeyboardInputContext *parent) {
  return new CuteQVirtualKeyboardInputEngine(parent);
}

//  void QVirtualKeyboardInputEngine::init()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QVirtualKeyboardInputEngine4initEv(
    QVirtualKeyboardInputEngine *self) {
  self->init();
}

//  QVirtualKeyboardInputEngine::~QVirtualKeyboardInputEngine()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QVirtualKeyboardInputEngineD1Ev(
    QVirtualKeyboardInputEngine *self) {
  delete self;
}

//  bool QVirtualKeyboardInputEngine::virtualKeyPress(Qt::Key key, const
//      QString &text, Qt::KeyboardModifiers modifiers, bool repeat)
extern "C" Q_DECL_EXPORT
bool ritual_ZN27QVirtualKeyboardInputEngine15virtualKeyPressEN2Qt3KeyERK7QString6QFlagsINS0_16KeyboardModifierEEb(
    QVirtualKeyboardInputEngine *self,
    Qt::Key key,
    const QString *text,
    int modifiers,
    bool repeat) {
  return self->virtualKeyPress(
      key,
      *text,
      QFlags<Qt::KeyboardModifier>::fromInt(modifiers),
      repeat);
}

//  void QVirtualKeyboardInputEngine::virtualKeyCancel()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QVirtualKeyboardInputEngine16virtualKeyCancelEv(
    QVirtualKeyboardInputEngine *self) {
  self->virtualKeyCancel();
}

//  bool QVirtualKeyboardInputEngine::virtualKeyRelease(Qt::Key key, const
//      QString &text, Qt::KeyboardModifiers modifiers)
extern "C" Q_DECL_EXPORT
bool ritual_ZN27QVirtualKeyboardInputEngine17virtualKeyReleaseEN2Qt3KeyERK7QString6QFlagsINS0_16KeyboardModifierEE(
    QVirtualKeyboardInputEngine *self,
    Qt::Key key,
    const QString *text,
    int modifiers) {
  return self->virtualKeyRelease(
      key,
      *text,
      QFlags<Qt::KeyboardModifier>::fromInt(modifiers));
}

//  bool QVirtualKeyboardInputEngine::virtualKeyClick(Qt::Key key, const
//      QString &text, Qt::KeyboardModifiers modifiers)
extern "C" Q_DECL_EXPORT
bool ritual_ZN27QVirtualKeyboardInputEngine15virtualKeyClickEN2Qt3KeyERK7QString6QFlagsINS0_16KeyboardModifierEE(
    QVirtualKeyboardInputEngine *self,
    Qt::Key key,
    const QString *text,
    int modifiers) {
  return self->virtualKeyClick(
      key,
      *text,
      QFlags<Qt::KeyboardModifier>::fromInt(modifiers));
}

//  QVirtualKeyboardInputContext *QVirtualKeyboardInputEngine::inputContext()
//      const
extern "C" Q_DECL_EXPORT
QVirtualKeyboardInputContext *ritual_ZNK27QVirtualKeyboardInputEngine12inputContextEv(
    const QVirtualKeyboardInputEngine *self) {
  return self->inputContext();
}

//  Qt::Key QVirtualKeyboardInputEngine::activeKey() const
extern "C" Q_DECL_EXPORT
Qt::Key ritual_ZNK27QVirtualKeyboardInputEngine9activeKeyEv(
    const QVirtualKeyboardInputEngine *self) {
  return self->activeKey();
}

//  Qt::Key QVirtualKeyboardInputEngine::previousKey() const
extern "C" Q_DECL_EXPORT
Qt::Key ritual_ZNK27QVirtualKeyboardInputEngine11previousKeyEv(
    const QVirtualKeyboardInputEngine *self) {
  return self->previousKey();
}

//  QVirtualKeyboardAbstractInputMethod
//      *QVirtualKeyboardInputEngine::inputMethod() const
extern "C" Q_DECL_EXPORT
QVirtualKeyboardAbstractInputMethod *ritual_ZNK27QVirtualKeyboardInputEngine11inputMethodEv(
    const QVirtualKeyboardInputEngine *self) {
  return self->inputMethod();
}

//  void QVirtualKeyboardInputEngine::setInputMethod(QVirtualKeyboardAbstract
//      InputMethod *inputMethod)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QVirtualKeyboardInputEngine14setInputMethodEP35QVirtualKeyboardAbstractInputMethod(
    QVirtualKeyboardInputEngine *self,
    QVirtualKeyboardAbstractInputMethod *inputMethod) {
  self->setInputMethod(inputMethod);
}

//  QList<int> QVirtualKeyboardInputEngine::inputModes() const
extern "C" Q_DECL_EXPORT
QList<int> *ritual_ZNK27QVirtualKeyboardInputEngine10inputModesEv(
    const QVirtualKeyboardInputEngine *self) {
  return new QList<int>(self->inputModes());
}

//  InputMode QVirtualKeyboardInputEngine::inputMode() const
extern "C" Q_DECL_EXPORT
QVirtualKeyboardInputEngine::InputMode ritual_ZNK27QVirtualKeyboardInputEngine9inputModeEv(
    const QVirtualKeyboardInputEngine *self) {
  return self->inputMode();
}

//  void QVirtualKeyboardInputEngine::setInputMode(InputMode inputMode)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QVirtualKeyboardInputEngine12setInputModeENS_9InputModeE(
    QVirtualKeyboardInputEngine *self,
    QVirtualKeyboardInputEngine::InputMode inputMode) {
  self->setInputMode(inputMode);
}

//  QVirtualKeyboardSelectionListModel
//      *QVirtualKeyboardInputEngine::wordCandidateListModel() const
extern "C" Q_DECL_EXPORT
QVirtualKeyboardSelectionListModel *ritual_ZNK27QVirtualKeyboardInputEngine22wordCandidateListModelEv(
    const QVirtualKeyboardInputEngine *self) {
  return self->wordCandidateListModel();
}

//  bool QVirtualKeyboardInputEngine::wordCandidateListVisibleHint() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK27QVirtualKeyboardInputEngine28wordCandidateListVisibleHintEv(
    const QVirtualKeyboardInputEngine *self) {
  return self->wordCandidateListVisibleHint();
}

//  QList<int> QVirtualKeyboardInputEngine::patternRecognitionModes() const
extern "C" Q_DECL_EXPORT
QList<int> *ritual_ZNK27QVirtualKeyboardInputEngine23patternRecognitionModesEv(
    const QVirtualKeyboardInputEngine *self) {
  return new QList<int>(self->patternRecognitionModes());
}

//  QVirtualKeyboardTrace *QVirtualKeyboardInputEngine::traceBegin(int
//      traceId, PatternRecognitionMode patternRecognitionMode, const
//      QVariantMap &traceCaptureDeviceInfo, const QVariantMap
//      &traceScreenInfo)
extern "C" Q_DECL_EXPORT
QVirtualKeyboardTrace *ritual_ZN27QVirtualKeyboardInputEngine10traceBeginEiNS_22PatternRecognitionModeERK4QMapI7QString8QVariantES6_(
    QVirtualKeyboardInputEngine *self,
    int traceId,
    QVirtualKeyboardInputEngine::PatternRecognitionMode patternRecognitionMode,
    const QMap<QString, QVariant> *traceCaptureDeviceInfo,
    const QMap<QString, QVariant> *traceScreenInfo) {
  return self->traceBegin(
      traceId,
      patternRecognitionMode,
      *traceCaptureDeviceInfo,
      *traceScreenInfo);
}

//  bool QVirtualKeyboardInputEngine::traceEnd(QVirtualKeyboardTrace *trace)
extern "C" Q_DECL_EXPORT
bool ritual_ZN27QVirtualKeyboardInputEngine8traceEndEP21QVirtualKeyboardTrace(
    QVirtualKeyboardInputEngine *self,
    QVirtualKeyboardTrace *trace) {
  return self->traceEnd(trace);
}

//  bool QVirtualKeyboardInputEngine::reselect(int cursorPosition, const
//      ReselectFlags &reselectFlags)
extern "C" Q_DECL_EXPORT
bool ritual_ZN27QVirtualKeyboardInputEngine8reselectEiRK6QFlagsINS_12ReselectFlagEE(
    QVirtualKeyboardInputEngine *self,
    int cursorPosition,
    const QVirtualKeyboardInputEngine::ReselectFlags *reselectFlags) {
  return self->reselect(cursorPosition, *reselectFlags);
}

//  bool QVirtualKeyboardInputEngine::clickPreeditText(int cursorPosition)
extern "C" Q_DECL_EXPORT
bool ritual_ZN27QVirtualKeyboardInputEngine16clickPreeditTextEi(
    QVirtualKeyboardInputEngine *self,
    int cursorPosition) {
  return self->clickPreeditText(cursorPosition);
}

//  void QVirtualKeyboardInputEngine::virtualKeyClicked(Qt::Key key, const
//      QString &text, Qt::KeyboardModifiers modifiers, bool isAutoRepeat)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QVirtualKeyboardInputEngine17virtualKeyClickedEN2Qt3KeyERK7QString6QFlagsINS0_16KeyboardModifierEEb(
    QVirtualKeyboardInputEngine *self,
    Qt::Key key,
    const QString *text,
    int modifiers,
    bool isAutoRepeat) {
  self->virtualKeyClicked(
      key,
      *text,
      QFlags<Qt::KeyboardModifier>::fromInt(modifiers),
      isAutoRepeat);
}

//  void QVirtualKeyboardInputEngine::activeKeyChanged(Qt::Key key)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QVirtualKeyboardInputEngine16activeKeyChangedEN2Qt3KeyE(
    QVirtualKeyboardInputEngine *self,
    Qt::Key key) {
  self->activeKeyChanged(key);
}

//  void QVirtualKeyboardInputEngine::previousKeyChanged(Qt::Key key)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QVirtualKeyboardInputEngine18previousKeyChangedEN2Qt3KeyE(
    QVirtualKeyboardInputEngine *self,
    Qt::Key key) {
  self->previousKeyChanged(key);
}

//  void QVirtualKeyboardInputEngine::inputMethodChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QVirtualKeyboardInputEngine18inputMethodChangedEv(
    QVirtualKeyboardInputEngine *self) {
  self->inputMethodChanged();
}

//  void QVirtualKeyboardInputEngine::inputMethodReset()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QVirtualKeyboardInputEngine16inputMethodResetEv(
    QVirtualKeyboardInputEngine *self) {
  self->inputMethodReset();
}

//  void QVirtualKeyboardInputEngine::inputMethodUpdate()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QVirtualKeyboardInputEngine17inputMethodUpdateEv(
    QVirtualKeyboardInputEngine *self) {
  self->inputMethodUpdate();
}

//  void QVirtualKeyboardInputEngine::inputModesChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QVirtualKeyboardInputEngine17inputModesChangedEv(
    QVirtualKeyboardInputEngine *self) {
  self->inputModesChanged();
}

//  void QVirtualKeyboardInputEngine::inputModeChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QVirtualKeyboardInputEngine16inputModeChangedEv(
    QVirtualKeyboardInputEngine *self) {
  self->inputModeChanged();
}

//  void QVirtualKeyboardInputEngine::patternRecognitionModesChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QVirtualKeyboardInputEngine30patternRecognitionModesChangedEv(
    QVirtualKeyboardInputEngine *self) {
  self->patternRecognitionModesChanged();
}

//  void QVirtualKeyboardInputEngine::wordCandidateListModelChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QVirtualKeyboardInputEngine29wordCandidateListModelChangedEv(
    QVirtualKeyboardInputEngine *self) {
  self->wordCandidateListModelChanged();
}

//  void QVirtualKeyboardInputEngine::wordCandidateListVisibleHintChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QVirtualKeyboardInputEngine35wordCandidateListVisibleHintChangedEv(
    QVirtualKeyboardInputEngine *self) {
  self->wordCandidateListVisibleHintChanged();
}

//  void QVirtualKeyboardInputEngine::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QVirtualKeyboardInputEngine5resetEv(
    QVirtualKeyboardInputEngine *self) {
  self->reset();
}

//  void QVirtualKeyboardInputEngine::update()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QVirtualKeyboardInputEngine6updateEv(
    QVirtualKeyboardInputEngine *self) {
  self->update();
}

//  void QVirtualKeyboardInputEngine::shiftChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QVirtualKeyboardInputEngine12shiftChangedEv(
    QVirtualKeyboardInputEngine *self) {
  self->shiftChanged();
}

//  void QVirtualKeyboardInputEngine::updateSelectionListModels()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QVirtualKeyboardInputEngine25updateSelectionListModelsEv(
    QVirtualKeyboardInputEngine *self) {
  self->updateSelectionListModels();
}

//  void QVirtualKeyboardInputEngine::updateInputModes()
extern "C" Q_DECL_EXPORT
void ritual_ZN27QVirtualKeyboardInputEngine16updateInputModesEv(
    QVirtualKeyboardInputEngine *self) {
  self->updateInputModes();
}

//  void QVirtualKeyboardInputEngine::timerEvent(QTimerEvent *timerEvent)
extern "C" Q_DECL_EXPORT
void ritual_ZN27QVirtualKeyboardInputEngine10timerEventEP11QTimerEvent(
    QVirtualKeyboardInputEngine *self,
    QTimerEvent *timerEvent) {
  self->timerEvent(timerEvent);
}

//  a Python function taken by a CuteQVirtualKeyboardInputEngine, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QVirtualKeyboardInputEngine(
    QVirtualKeyboardInputEngine *self,
    const char *key,
    void *call) {
  return static_cast<CuteQVirtualKeyboardInputEngine *>(self)->take(key, call);
}

//  the method list moc wrote for QVirtualKeyboardInputEngine, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QVirtualKeyboardInputEngine() {
  return &QVirtualKeyboardInputEngine::staticMetaObject;
}

//  void QVirtualKeyboardInputEngine::timerEvent(QTimerEvent *timerEvent)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN27QVirtualKeyboardInputEngine10timerEventEP11QTimerEvent(
    QVirtualKeyboardInputEngine *self,
    QTimerEvent *timerEvent) {
  static_cast<OwnQVirtualKeyboardInputEngine *>(self)->OwnQVirtualKeyboardInputEngine::timerEvent(
      timerEvent);
}

//  a QList<int> a ritual of QVirtualKeyboardInputEngine gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QVirtualKeyboardInputEngine__QList_int(QList<int> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QList<QVirtualKeyboardInputEngine::InputMode>::QList()
extern "C" Q_DECL_EXPORT
QList<QVirtualKeyboardInputEngine::InputMode> *ritual_list_make_QVirtualKeyboardInputEngine__InputMode() {
  return new QList<QVirtualKeyboardInputEngine::InputMode>();
}

//  void QList<QVirtualKeyboardInputEngine::InputMode>::append(const
//      QVirtualKeyboardInputEngine::InputMode &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QVirtualKeyboardInputEngine__InputMode(
    QList<QVirtualKeyboardInputEngine::InputMode> *self,
    QVirtualKeyboardInputEngine::InputMode element) {
  self->append(element);
}

//  qsizetype QList<QVirtualKeyboardInputEngine::InputMode>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QVirtualKeyboardInputEngine__InputMode(
    const QList<QVirtualKeyboardInputEngine::InputMode> *self) {
  return self->size();
}

//  const QVirtualKeyboardInputEngine::InputMode
//      &QList<QVirtualKeyboardInputEngine::InputMode>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QVirtualKeyboardInputEngine::InputMode ritual_list_at_QVirtualKeyboardInputEngine__InputMode(
    const QList<QVirtualKeyboardInputEngine::InputMode> *self,
    long long index) {
  return self->at(index);
}

//  QList<QVirtualKeyboardInputEngine::InputMode>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QVirtualKeyboardInputEngine__InputMode(
    QList<QVirtualKeyboardInputEngine::InputMode> *self) {
  delete self;
}

//  QList<QVirtualKeyboardInputEngine::PatternRecognitionMode>::QList()
extern "C" Q_DECL_EXPORT
QList<QVirtualKeyboardInputEngine::PatternRecognitionMode> *ritual_list_make_QVirtualKeyboardInputEngine__PatternRecognitionMode() {
  return new QList<QVirtualKeyboardInputEngine::PatternRecognitionMode>();
}

//  void
//      QList<QVirtualKeyboardInputEngine::PatternRecognitionMode>::append(co
//      nst QVirtualKeyboardInputEngine::PatternRecognitionMode &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QVirtualKeyboardInputEngine__PatternRecognitionMode(
    QList<QVirtualKeyboardInputEngine::PatternRecognitionMode> *self,
    QVirtualKeyboardInputEngine::PatternRecognitionMode element) {
  self->append(element);
}

//  qsizetype
//      QList<QVirtualKeyboardInputEngine::PatternRecognitionMode>::size()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QVirtualKeyboardInputEngine__PatternRecognitionMode(
    const QList<QVirtualKeyboardInputEngine::PatternRecognitionMode> *self) {
  return self->size();
}

//  const QVirtualKeyboardInputEngine::PatternRecognitionMode
//      &QList<QVirtualKeyboardInputEngine::PatternRecognitionMode>::at(qsize
//      type i) const
extern "C" Q_DECL_EXPORT
QVirtualKeyboardInputEngine::PatternRecognitionMode ritual_list_at_QVirtualKeyboardInputEngine__PatternRecognitionMode(
    const QList<QVirtualKeyboardInputEngine::PatternRecognitionMode> *self,
    long long index) {
  return self->at(index);
}

//  QList<QVirtualKeyboardInputEngine::PatternRecognitionMode>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QVirtualKeyboardInputEngine__PatternRecognitionMode(
    QList<QVirtualKeyboardInputEngine::PatternRecognitionMode> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<QVirtualKeyboardInputEngine::InputMode>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QVirtualKeyboardInputEngine__InputMode() {
  return new QMetaType(QMetaType::fromType<QList<QVirtualKeyboardInputEngine::InputMode>>());
}

//  the QMetaSequence of QList<QVirtualKeyboardInputEngine::InputMode>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QVirtualKeyboardInputEngine__InputMode() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QVirtualKeyboardInputEngine::InputMode>>());
}

//  the QMetaType of
//      QList<QVirtualKeyboardInputEngine::PatternRecognitionMode>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QVirtualKeyboardInputEngine__PatternRecognitionMode() {
  return new QMetaType(QMetaType::fromType<QList<QVirtualKeyboardInputEngine::PatternRecognitionMode>>());
}

//  the QMetaSequence of
//      QList<QVirtualKeyboardInputEngine::PatternRecognitionMode>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QVirtualKeyboardInputEngine__PatternRecognitionMode() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QVirtualKeyboardInputEngine::PatternRecognitionMode>>());
}
