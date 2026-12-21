//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qapplication.h, Qt 6.12.0. Edited by hand on 2026-11-25: added
//  by hand, instances of templates of the class: 2. Kept as it is when the
//  generator runs again.
//  Edited by hand on 2026-12-21 (his order of 2026-12-14):
//  'CuteOpenPosts', with 'notify' and 'compressEvent' of the Cute++ class and
//  the ritual of Qt's own 'compressEvent', which gives an int: a function of
//  Python that 'compressEvent' asks runs with the lock of the list open.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qapplication.h>
#include <QtCore/qstring.h>
#include <QtGui/qpalette.h>
#include <QtGui/qfont.h>
#include <QtGui/qfontmetrics.h>
#include <QtWidgets/qwidget.h>
#include <QtCore/qpoint.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/qpointer.h>
#include <QtCore/qthread.h>
#include <QtCore/private/qthread_p.h>
#include <QtGui/qguiapplication_platform.h>

//  Only a class built on QApplication may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQApplication : QApplication {
  using QApplication::event;
  using QApplication::compressEvent;
};

#if !defined(QT_NO_QOBJECT)
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  By hand on 2026-12-21: what a function of Python asked by
//  'compressEvent' runs inside. Qt asks with the lock of the list of posted
//  events closed, and posting any event to an object of that thread waits for
//  the lock: a widget updated, a QObject Python lets go of, so also Python's
//  collector, would stop the program for good. So the lock is open while
//  Python runs, and closed again before Qt goes on. What may have changed
//  meanwhile is looked at before Qt reads it:
//
//  - the event may be over: Qt's own 'compressEvent', asked by the function,
//    deletes the event it compresses;
//  - the receiver may be gone, or live in another thread: the event is
//    deleted, or posted there, and Qt is told it is over;
//  - the list goes with the last object of its thread: 'anchor' lives in the
//    thread meanwhile, where that is another one than this.
struct CuteOpenPosts {
  inline static thread_local CuteOpenPosts *current = nullptr;
  inline static thread_local bool anchoring = false;

  QEvent *event;
  QPostEventList *list;
  QPointer<QObject> receiver;
  QThread *thread;
  CuteOpenPosts *before;
  QObject *anchor = nullptr;
  bool over = false;

  CuteOpenPosts(QEvent *event, QObject *receiver, QPostEventList *list)
      : event(event), list(list), receiver(receiver),
        thread(receiver->thread()), before(current) {
    current = this;
    list->mutex.unlock();
    if (thread != QThread::currentThread()) {
      //  Qt sends the anchor an event as it moves, which 'notify' below
      //  keeps from the program.
      anchoring = true;
      anchor = new QObject;
      anchor->moveToThread(thread);
      anchoring = false;
    }
  }

  //  Closes the lock again, and says whether the event is over.
  bool close(bool compressed) {
    current = before;
    if (compressed && !over) {
      delete event;
      over = true;
    }
    for (;;) {
      list->mutex.lock();
      if (receiver && receiver->thread() == thread) {
        delete anchor;
        return over;
      }
      //  The anchor stays: nothing else may hold the list now.
      if (over) return true;
      list->mutex.unlock();
      over = true;
      if (receiver) {
        QCoreApplication::postEvent(receiver, event);
      } else {
        delete event;
      }
    }
  }
};

#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#endif  // !defined(QT_NO_QOBJECT)

//  A QApplication that Python can take functions over in. Every QApplication
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQApplicationCall0)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQApplicationCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef bool (*CuteQApplicationCall2)(const void *, QEvent *, QObject *, QPostEventList *, int *);
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQApplicationCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQApplicationCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQApplicationCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQApplicationCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQApplicationCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQApplicationCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQApplication : public QApplication {
public:
  using QApplication::QApplication;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN16QCoreApplication6notifyEP7QObjectP6QEvent")) {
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
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZN16QCoreApplication13compressEventEP6QEventP7QObjectP14QPostEventList")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[7] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[8] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QApplication::notify(QObject *a0, QEvent *a1)
  bool notify(QObject *a0, QEvent *a1) override {
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (CuteOpenPosts::anchoring) return true;
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (taken[0]) {
      int handled = 0;
      CuteQApplicationCall0 call = reinterpret_cast<CuteQApplicationCall0>(taken[0]);
      bool given = call(this, a0, a1, &handled);
      if (handled) return given;
    }
    return QApplication::notify(a0, a1);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QApplication::event(QEvent *a0)
  bool event(QEvent *a0) override {
    if (taken[1]) {
      int handled = 0;
      CuteQApplicationCall1 call = reinterpret_cast<CuteQApplicationCall1>(taken[1]);
      bool given = call(this, a0, &handled);
      if (handled) return given;
    }
    return QApplication::event(a0);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
  //  bool QApplication::compressEvent(QEvent *a0, QObject *receiver,
  //      QPostEventList *a2)
  bool compressEvent(
      QEvent *a0,
      QObject *receiver,
      QPostEventList *a2) override {
    //  An object with no thread is delivered nothing: Qt's own is asked.
    if (taken[2] && receiver->thread()) {
      int handled = 0;
      CuteQApplicationCall2 call = reinterpret_cast<CuteQApplicationCall2>(taken[2]);
      CuteOpenPosts open(a0, receiver, a2);
      bool given = call(this, a0, receiver, a2, &handled);
      if (open.close(handled && given)) return true;
      if (handled) return false;
    }
    return QApplication::compressEvent(a0, receiver, a2);
  }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQApplicationCall3 call = reinterpret_cast<CuteQApplicationCall3>(taken[3]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQApplicationCall4 call = reinterpret_cast<CuteQApplicationCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[5]) {
      int handled = 0;
      CuteQApplicationCall5 call = reinterpret_cast<CuteQApplicationCall5>(taken[5]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[6]) {
      int handled = 0;
      CuteQApplicationCall6 call = reinterpret_cast<CuteQApplicationCall6>(taken[6]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[7]) {
      int handled = 0;
      CuteQApplicationCall7 call = reinterpret_cast<CuteQApplicationCall7>(taken[7]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[8]) {
      int handled = 0;
      CuteQApplicationCall8 call = reinterpret_cast<CuteQApplicationCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QApplication::metaObject();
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
    return QApplication::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QApplication::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK12QApplication10metaObjectEv(
    const QApplication *self) {
  return self->metaObject();
}

//  void *QApplication::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN12QApplication11qt_metacastEPKc(
    QApplication *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QApplication::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN12QApplication11qt_metacallEN11QMetaObject4CallEiPPv(
    QApplication *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QApplication::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QApplication2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QApplication::tr(s, c, n));
}

#if !(defined(Q_QDOC))
//  QApplication::QApplication(int &argc, char **argv, int a2)
extern "C" Q_DECL_EXPORT
QApplication *ritual_ZN12QApplicationC1ERiPPci(
    int *argc,
    char **argv,
    int a2) {
  return new CuteQApplication(*argc, argv, a2);
}
#endif  // !(defined(Q_QDOC))

//  QApplication::~QApplication()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QApplicationD1Ev(QApplication *self) {
  delete self;
}

//  QStyle *QApplication::style()
extern "C" Q_DECL_EXPORT
QStyle *ritual_ZN12QApplication5styleEv() {
  return QApplication::style();
}

//  void QApplication::setStyle(QStyle *a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QApplication8setStyleEP6QStyle(QStyle *a0) {
  QApplication::setStyle(a0);
}

//  QStyle *QApplication::setStyle(const QString &a0)
extern "C" Q_DECL_EXPORT
QStyle *ritual_ZN12QApplication8setStyleERK7QString(const QString *a0) {
  return QApplication::setStyle(*a0);
}

//  QPalette QApplication::palette(const QWidget *a0)
extern "C" Q_DECL_EXPORT
QPalette *ritual_ZN12QApplication7paletteEPK7QWidget(const QWidget *a0) {
  return new QPalette(QApplication::palette(a0));
}

//  QPalette QApplication::palette(const char *className)
extern "C" Q_DECL_EXPORT
QPalette *ritual_ZN12QApplication7paletteEPKc(const char *className) {
  return new QPalette(QApplication::palette(className));
}

//  void QApplication::setPalette(const QPalette &a0, const char *className)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QApplication10setPaletteERK8QPalettePKc(
    const QPalette *a0,
    const char *className) {
  QApplication::setPalette(*a0, className);
}

//  QFont QApplication::font()
extern "C" Q_DECL_EXPORT
QFont *ritual_ZN12QApplication4fontEv() {
  return new QFont(QApplication::font());
}

//  QFont QApplication::font(const QWidget *a0)
extern "C" Q_DECL_EXPORT
QFont *ritual_ZN12QApplication4fontEPK7QWidget(const QWidget *a0) {
  return new QFont(QApplication::font(a0));
}

//  QFont QApplication::font(const char *className)
extern "C" Q_DECL_EXPORT
QFont *ritual_ZN12QApplication4fontEPKc(const char *className) {
  return new QFont(QApplication::font(className));
}

//  void QApplication::setFont(const QFont &a0, const char *className)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QApplication7setFontERK5QFontPKc(
    const QFont *a0,
    const char *className) {
  QApplication::setFont(*a0, className);
}

#if QT_DEPRECATED_SINCE(6,0)
//  QFontMetrics QApplication::fontMetrics()
extern "C" Q_DECL_EXPORT
QFontMetrics *ritual_ZN12QApplication11fontMetricsEv() {
  return new QFontMetrics(QApplication::fontMetrics());
}
#endif  // QT_DEPRECATED_SINCE(6,0)

//  QWidgetList QApplication::allWidgets()
extern "C" Q_DECL_EXPORT
QList<QWidget *> *ritual_ZN12QApplication10allWidgetsEv() {
  return new QList<QWidget *>(QApplication::allWidgets());
}

//  QWidgetList QApplication::topLevelWidgets()
extern "C" Q_DECL_EXPORT
QList<QWidget *> *ritual_ZN12QApplication15topLevelWidgetsEv() {
  return new QList<QWidget *>(QApplication::topLevelWidgets());
}

//  QWidget *QApplication::activePopupWidget()
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZN12QApplication17activePopupWidgetEv() {
  return QApplication::activePopupWidget();
}

//  QWidget *QApplication::activeModalWidget()
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZN12QApplication17activeModalWidgetEv() {
  return QApplication::activeModalWidget();
}

//  QWidget *QApplication::focusWidget()
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZN12QApplication11focusWidgetEv() {
  return QApplication::focusWidget();
}

//  QWidget *QApplication::activeWindow()
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZN12QApplication12activeWindowEv() {
  return QApplication::activeWindow();
}

#if QT_DEPRECATED_SINCE(6, 5)
//  void QApplication::setActiveWindow(QWidget *act)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QApplication15setActiveWindowEP7QWidget(QWidget *act) {
  QApplication::setActiveWindow(act);
}
#endif  // QT_DEPRECATED_SINCE(6, 5)

//  QWidget *QApplication::widgetAt(const QPoint &p)
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZN12QApplication8widgetAtERK6QPoint(const QPoint *p) {
  return QApplication::widgetAt(*p);
}

//  QWidget *QApplication::widgetAt(int x, int y)
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZN12QApplication8widgetAtEii(int x, int y) {
  return QApplication::widgetAt(x, y);
}

//  QWidget *QApplication::topLevelAt(const QPoint &p)
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZN12QApplication10topLevelAtERK6QPoint(const QPoint *p) {
  return QApplication::topLevelAt(*p);
}

//  QWidget *QApplication::topLevelAt(int x, int y)
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZN12QApplication10topLevelAtEii(int x, int y) {
  return QApplication::topLevelAt(x, y);
}

//  void QApplication::beep()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QApplication4beepEv() {
  QApplication::beep();
}

//  void QApplication::alert(QWidget *widget, int duration)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QApplication5alertEP7QWidgeti(
    QWidget *widget,
    int duration) {
  QApplication::alert(widget, duration);
}

//  void QApplication::setCursorFlashTime(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QApplication18setCursorFlashTimeEi(int a0) {
  QApplication::setCursorFlashTime(a0);
}

//  int QApplication::cursorFlashTime()
extern "C" Q_DECL_EXPORT
int ritual_ZN12QApplication15cursorFlashTimeEv() {
  return QApplication::cursorFlashTime();
}

//  void QApplication::setDoubleClickInterval(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QApplication22setDoubleClickIntervalEi(int a0) {
  QApplication::setDoubleClickInterval(a0);
}

//  int QApplication::doubleClickInterval()
extern "C" Q_DECL_EXPORT
int ritual_ZN12QApplication19doubleClickIntervalEv() {
  return QApplication::doubleClickInterval();
}

//  void QApplication::setKeyboardInputInterval(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QApplication24setKeyboardInputIntervalEi(int a0) {
  QApplication::setKeyboardInputInterval(a0);
}

//  int QApplication::keyboardInputInterval()
extern "C" Q_DECL_EXPORT
int ritual_ZN12QApplication21keyboardInputIntervalEv() {
  return QApplication::keyboardInputInterval();
}

#if QT_CONFIG(wheelevent)
//  void QApplication::setWheelScrollLines(int a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QApplication19setWheelScrollLinesEi(int a0) {
  QApplication::setWheelScrollLines(a0);
}
#endif  // QT_CONFIG(wheelevent)

#if QT_CONFIG(wheelevent)
//  int QApplication::wheelScrollLines()
extern "C" Q_DECL_EXPORT
int ritual_ZN12QApplication16wheelScrollLinesEv() {
  return QApplication::wheelScrollLines();
}
#endif  // QT_CONFIG(wheelevent)

//  void QApplication::setStartDragTime(int ms)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QApplication16setStartDragTimeEi(int ms) {
  QApplication::setStartDragTime(ms);
}

//  int QApplication::startDragTime()
extern "C" Q_DECL_EXPORT
int ritual_ZN12QApplication13startDragTimeEv() {
  return QApplication::startDragTime();
}

//  void QApplication::setStartDragDistance(int l)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QApplication20setStartDragDistanceEi(int l) {
  QApplication::setStartDragDistance(l);
}

//  int QApplication::startDragDistance()
extern "C" Q_DECL_EXPORT
int ritual_ZN12QApplication17startDragDistanceEv() {
  return QApplication::startDragDistance();
}

//  bool QApplication::isEffectEnabled(Qt::UIEffect a0)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QApplication15isEffectEnabledEN2Qt8UIEffectE(
    Qt::UIEffect a0) {
  return QApplication::isEffectEnabled(a0);
}

//  void QApplication::setEffectEnabled(Qt::UIEffect a0, bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QApplication16setEffectEnabledEN2Qt8UIEffectEb(
    Qt::UIEffect a0,
    bool enable) {
  QApplication::setEffectEnabled(a0, enable);
}

//  int QApplication::exec()
extern "C" Q_DECL_EXPORT
int ritual_ZN12QApplication4execEv() {
  return QApplication::exec();
}

//  bool QApplication::notify(QObject *a0, QEvent *a1)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QApplication6notifyEP7QObjectP6QEvent(
    QApplication *self,
    QObject *a0,
    QEvent *a1) {
  return self->notify(a0, a1);
}

//  void *QApplication::resolveInterface(const char *name, int revision)
//      const
extern "C" Q_DECL_EXPORT
void *ritual_ZNK12QApplication16resolveInterfaceEPKci(
    const QApplication *self,
    const char *name,
    int revision) {
  return self->resolveInterface(name, revision);
}

//  void QApplication::focusChanged(QWidget *old, QWidget *now)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QApplication12focusChangedEP7QWidgetS1_(
    QApplication *self,
    QWidget *old,
    QWidget *now) {
  self->focusChanged(old, now);
}

//  QString QApplication::styleSheet() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12QApplication10styleSheetEv(const QApplication *self) {
  return new QString(self->styleSheet());
}

//  bool QApplication::autoSipEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QApplication14autoSipEnabledEv(const QApplication *self) {
  return self->autoSipEnabled();
}

#if !defined(QT_NO_STYLE_STYLESHEET)
//  void QApplication::setStyleSheet(const QString &sheet)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QApplication13setStyleSheetERK7QString(
    QApplication *self,
    const QString *sheet) {
  self->setStyleSheet(*sheet);
}
#endif  // !defined(QT_NO_STYLE_STYLESHEET)

//  void QApplication::setAutoSipEnabled(const bool enabled)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QApplication17setAutoSipEnabledEb(
    QApplication *self,
    bool enabled) {
  self->setAutoSipEnabled(enabled);
}

//  void QApplication::closeAllWindows()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QApplication15closeAllWindowsEv() {
  QApplication::closeAllWindows();
}

//  void QApplication::aboutQt()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QApplication7aboutQtEv() {
  QApplication::aboutQt();
}

//  bool QApplication::event(QEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QApplication5eventEP6QEvent(QApplication *self, QEvent *a0) {
  return self->event(a0);
}

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)



//  a Python function taken by a CuteQApplication, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QApplication(
    QApplication *self,
    const char *key,
    void *call) {
  return static_cast<CuteQApplication *>(self)->take(key, call);
}

//  the method list moc wrote for QApplication, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QApplication() {
  return &QApplication::staticMetaObject;
}

//  bool QApplication::notify(QObject *a0, QEvent *a1)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN12QApplication6notifyEP7QObjectP6QEvent(
    QApplication *self,
    QObject *a0,
    QEvent *a1) {
  return self->QApplication::notify(a0, a1);
}

//  bool QApplication::event(QEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN12QApplication5eventEP6QEvent(
    QApplication *self,
    QEvent *a0) {
  return static_cast<OwnQApplication *>(self)->OwnQApplication::event(a0);
}

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  bool QApplication::compressEvent(QEvent *a0, QObject *receiver,
//      QPostEventList *a2)
extern "C" Q_DECL_EXPORT
int ritual_own_ZN12QApplication13compressEventEP6QEventP7QObjectP14QPostEventList(
    QApplication *self,
    QEvent *,
    QObject *receiver,
    QPostEventList *a2) {
  //  Asked by the function of Python 'compressEvent' asked, of the event it
  //  was asked about: 1 where Qt compressed and deleted it, 0 where not, and
  //  2 where this thread is not asked about this list, or the event is over.
  CuteOpenPosts *open = CuteOpenPosts::current;
  if (!open || open->list != a2 || open->over) return 2;
  a2->mutex.lock();
  const bool given = static_cast<OwnQApplication *>(self)->OwnQApplication::compressEvent(
      open->event,
      receiver,
      a2);
  a2->mutex.unlock();
  open->over = given;
  return given ? 1 : 0;
}
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

#if QT_CONFIG(xcb)
//  QNativeInterface::QX11Application
//      *QApplication::nativeInterface<QNativeInterface::QX11Application>()
//      const
extern "C" Q_DECL_EXPORT
QNativeInterface::QX11Application *ritual_ZNK12QApplication15nativeInterfaceIN16QNativeInterface15QX11ApplicationENS1_7Private15NativeInterfaceIS2_EES_Lb1EEEPT_v(
    const QApplication *self) {
  return self->nativeInterface<QNativeInterface::QX11Application>();
}
#endif  // QT_CONFIG(xcb)

#if QT_CONFIG(wayland)
//  QNativeInterface::QWaylandApplication
//      *QApplication::nativeInterface<QNativeInterface::QWaylandApplication>()
//      const
extern "C" Q_DECL_EXPORT
QNativeInterface::QWaylandApplication *ritual_ZNK12QApplication15nativeInterfaceIN16QNativeInterface19QWaylandApplicationENS1_7Private15NativeInterfaceIS2_EES_Lb1EEEPT_v(
    const QApplication *self) {
  return self->nativeInterface<QNativeInterface::QWaylandApplication>();
}
#endif  // QT_CONFIG(wayland)
