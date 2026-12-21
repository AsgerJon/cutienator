//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qguiapplication.h, Qt 6.12.0. Edited by hand on 2026-11-25: added
//  by hand, instances of templates of the class: 2. Kept as it is when the
//  generator runs again.
//  Edited by hand on 2026-12-15:
//  ritual_cute_gui_application_native_interface added at the end, for
//  QGuiApplication.platformNativeInterface, which gives a
//  QPlatformNativeInterface, an eldritch class.
//  Edited by hand on 2026-12-21 (his order of 2026-12-14):
//  'CuteOpenPosts', with 'notify' and 'compressEvent' of the Cute++ class and
//  the ritual of Qt's own 'compressEvent', which gives an int: a function of
//  Python that 'compressEvent' asks runs with the lock of the list open.
#include <QtGui/qguiapplication.h>
#include <QtCore/qstring.h>
#include <QtGui/qwindow.h>
#include <QtCore/qpoint.h>
#include <QtGui/qicon.h>
#include <QtGui/qscreen.h>
#include <QtGui/qcursor.h>
#include <QtGui/qfont.h>
#include <QtGui/qpalette.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#include <QtCore/qpointer.h>
#include <QtCore/qthread.h>
#include <QtCore/private/qthread_p.h>
#include <QtGui/qguiapplication_platform.h>

//  Only a class built on QGuiApplication may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQGuiApplication : QGuiApplication {
  using QGuiApplication::event;
  using QGuiApplication::compressEvent;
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

//  A QGuiApplication that Python can take functions over in. Every QGuiApplication
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQGuiApplicationCall0)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQGuiApplicationCall1)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef bool (*CuteQGuiApplicationCall2)(const void *, QEvent *, QObject *, QPostEventList *, int *);
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQGuiApplicationCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGuiApplicationCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGuiApplicationCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGuiApplicationCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGuiApplicationCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQGuiApplicationCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQGuiApplication : public QGuiApplication {
public:
  using QGuiApplication::QGuiApplication;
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
  //  bool QGuiApplication::notify(QObject *a0, QEvent *a1)
  bool notify(QObject *a0, QEvent *a1) override {
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (CuteOpenPosts::anchoring) return true;
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (taken[0]) {
      int handled = 0;
      CuteQGuiApplicationCall0 call = reinterpret_cast<CuteQGuiApplicationCall0>(taken[0]);
      bool given = call(this, a0, a1, &handled);
      if (handled) return given;
    }
    return QGuiApplication::notify(a0, a1);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QGuiApplication::event(QEvent *a0)
  bool event(QEvent *a0) override {
    if (taken[1]) {
      int handled = 0;
      CuteQGuiApplicationCall1 call = reinterpret_cast<CuteQGuiApplicationCall1>(taken[1]);
      bool given = call(this, a0, &handled);
      if (handled) return given;
    }
    return QGuiApplication::event(a0);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
  //  bool QGuiApplication::compressEvent(QEvent *a0, QObject *receiver,
  //      QPostEventList *a2)
  bool compressEvent(
      QEvent *a0,
      QObject *receiver,
      QPostEventList *a2) override {
    //  An object with no thread is delivered nothing: Qt's own is asked.
    if (taken[2] && receiver->thread()) {
      int handled = 0;
      CuteQGuiApplicationCall2 call = reinterpret_cast<CuteQGuiApplicationCall2>(taken[2]);
      CuteOpenPosts open(a0, receiver, a2);
      bool given = call(this, a0, receiver, a2, &handled);
      if (open.close(handled && given)) return true;
      if (handled) return false;
    }
    return QGuiApplication::compressEvent(a0, receiver, a2);
  }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQGuiApplicationCall3 call = reinterpret_cast<CuteQGuiApplicationCall3>(taken[3]);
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
      CuteQGuiApplicationCall4 call = reinterpret_cast<CuteQGuiApplicationCall4>(taken[4]);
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
      CuteQGuiApplicationCall5 call = reinterpret_cast<CuteQGuiApplicationCall5>(taken[5]);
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
      CuteQGuiApplicationCall6 call = reinterpret_cast<CuteQGuiApplicationCall6>(taken[6]);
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
      CuteQGuiApplicationCall7 call = reinterpret_cast<CuteQGuiApplicationCall7>(taken[7]);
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
      CuteQGuiApplicationCall8 call = reinterpret_cast<CuteQGuiApplicationCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QGuiApplication::metaObject();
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
    return QGuiApplication::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QGuiApplication::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK15QGuiApplication10metaObjectEv(
    const QGuiApplication *self) {
  return self->metaObject();
}

//  void *QGuiApplication::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN15QGuiApplication11qt_metacastEPKc(
    QGuiApplication *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QGuiApplication::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN15QGuiApplication11qt_metacallEN11QMetaObject4CallEiPPv(
    QGuiApplication *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QGuiApplication::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15QGuiApplication2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QGuiApplication::tr(s, c, n));
}

#if !(defined(Q_QDOC))
//  QGuiApplication::QGuiApplication(int &argc, char **argv, int a2)
extern "C" Q_DECL_EXPORT
QGuiApplication *ritual_ZN15QGuiApplicationC1ERiPPci(
    int *argc,
    char **argv,
    int a2) {
  return new CuteQGuiApplication(*argc, argv, a2);
}
#endif  // !(defined(Q_QDOC))

//  QGuiApplication::~QGuiApplication()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGuiApplicationD1Ev(QGuiApplication *self) {
  delete self;
}

//  void QGuiApplication::setApplicationDisplayName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGuiApplication25setApplicationDisplayNameERK7QString(
    const QString *name) {
  QGuiApplication::setApplicationDisplayName(*name);
}

//  QString QGuiApplication::applicationDisplayName()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15QGuiApplication22applicationDisplayNameEv() {
  return new QString(QGuiApplication::applicationDisplayName());
}

//  void QGuiApplication::setBadgeNumber(qint64 number)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGuiApplication14setBadgeNumberEx(
    QGuiApplication *self,
    qint64 number) {
  self->setBadgeNumber(number);
}

//  void QGuiApplication::setDesktopFileName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGuiApplication18setDesktopFileNameERK7QString(
    const QString *name) {
  QGuiApplication::setDesktopFileName(*name);
}

//  QString QGuiApplication::desktopFileName()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15QGuiApplication15desktopFileNameEv() {
  return new QString(QGuiApplication::desktopFileName());
}

//  QWindowList QGuiApplication::allWindows()
extern "C" Q_DECL_EXPORT
QList<QWindow *> *ritual_ZN15QGuiApplication10allWindowsEv() {
  return new QList<QWindow *>(QGuiApplication::allWindows());
}

//  QWindowList QGuiApplication::topLevelWindows()
extern "C" Q_DECL_EXPORT
QList<QWindow *> *ritual_ZN15QGuiApplication15topLevelWindowsEv() {
  return new QList<QWindow *>(QGuiApplication::topLevelWindows());
}

//  QWindow *QGuiApplication::topLevelAt(const QPoint &pos)
extern "C" Q_DECL_EXPORT
QWindow *ritual_ZN15QGuiApplication10topLevelAtERK6QPoint(
    const QPoint *pos) {
  return QGuiApplication::topLevelAt(*pos);
}

//  void QGuiApplication::setWindowIcon(const QIcon &icon)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGuiApplication13setWindowIconERK5QIcon(const QIcon *icon) {
  QGuiApplication::setWindowIcon(*icon);
}

//  QIcon QGuiApplication::windowIcon()
extern "C" Q_DECL_EXPORT
QIcon *ritual_ZN15QGuiApplication10windowIconEv() {
  return new QIcon(QGuiApplication::windowIcon());
}

//  QString QGuiApplication::platformName()
extern "C" Q_DECL_EXPORT
QString *ritual_ZN15QGuiApplication12platformNameEv() {
  return new QString(QGuiApplication::platformName());
}

//  QWindow *QGuiApplication::modalWindow()
extern "C" Q_DECL_EXPORT
QWindow *ritual_ZN15QGuiApplication11modalWindowEv() {
  return QGuiApplication::modalWindow();
}

//  QWindow *QGuiApplication::focusWindow()
extern "C" Q_DECL_EXPORT
QWindow *ritual_ZN15QGuiApplication11focusWindowEv() {
  return QGuiApplication::focusWindow();
}

//  QObject *QGuiApplication::focusObject()
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN15QGuiApplication11focusObjectEv() {
  return QGuiApplication::focusObject();
}

//  QScreen *QGuiApplication::primaryScreen()
extern "C" Q_DECL_EXPORT
QScreen *ritual_ZN15QGuiApplication13primaryScreenEv() {
  return QGuiApplication::primaryScreen();
}

//  QList<QScreen *> QGuiApplication::screens()
extern "C" Q_DECL_EXPORT
QList<QScreen *> *ritual_ZN15QGuiApplication7screensEv() {
  return new QList<QScreen *>(QGuiApplication::screens());
}

//  QScreen *QGuiApplication::screenAt(const QPoint &point)
extern "C" Q_DECL_EXPORT
QScreen *ritual_ZN15QGuiApplication8screenAtERK6QPoint(const QPoint *point) {
  return QGuiApplication::screenAt(*point);
}

//  qreal QGuiApplication::devicePixelRatio() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK15QGuiApplication16devicePixelRatioEv(
    const QGuiApplication *self) {
  return self->devicePixelRatio();
}

#if !defined(QT_NO_CURSOR)
//  QCursor *QGuiApplication::overrideCursor()
extern "C" Q_DECL_EXPORT
QCursor *ritual_ZN15QGuiApplication14overrideCursorEv() {
  return QGuiApplication::overrideCursor();
}
#endif  // !defined(QT_NO_CURSOR)

#if !defined(QT_NO_CURSOR)
//  void QGuiApplication::setOverrideCursor(const QCursor &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGuiApplication17setOverrideCursorERK7QCursor(
    const QCursor *a0) {
  QGuiApplication::setOverrideCursor(*a0);
}
#endif  // !defined(QT_NO_CURSOR)

#if !defined(QT_NO_CURSOR)
//  void QGuiApplication::changeOverrideCursor(const QCursor &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGuiApplication20changeOverrideCursorERK7QCursor(
    const QCursor *a0) {
  QGuiApplication::changeOverrideCursor(*a0);
}
#endif  // !defined(QT_NO_CURSOR)

#if !defined(QT_NO_CURSOR)
//  void QGuiApplication::restoreOverrideCursor()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGuiApplication21restoreOverrideCursorEv() {
  QGuiApplication::restoreOverrideCursor();
}
#endif  // !defined(QT_NO_CURSOR)

//  QFont QGuiApplication::font()
extern "C" Q_DECL_EXPORT
QFont *ritual_ZN15QGuiApplication4fontEv() {
  return new QFont(QGuiApplication::font());
}

//  void QGuiApplication::setFont(const QFont &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGuiApplication7setFontERK5QFont(const QFont *a0) {
  QGuiApplication::setFont(*a0);
}

#if !defined(QT_NO_CLIPBOARD)
//  QClipboard *QGuiApplication::clipboard()
extern "C" Q_DECL_EXPORT
QClipboard *ritual_ZN15QGuiApplication9clipboardEv() {
  return QGuiApplication::clipboard();
}
#endif  // !defined(QT_NO_CLIPBOARD)

//  QPalette QGuiApplication::palette()
extern "C" Q_DECL_EXPORT
QPalette *ritual_ZN15QGuiApplication7paletteEv() {
  return new QPalette(QGuiApplication::palette());
}

//  void QGuiApplication::setPalette(const QPalette &pal)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGuiApplication10setPaletteERK8QPalette(
    const QPalette *pal) {
  QGuiApplication::setPalette(*pal);
}

//  Qt::KeyboardModifiers QGuiApplication::keyboardModifiers()
extern "C" Q_DECL_EXPORT
int ritual_ZN15QGuiApplication17keyboardModifiersEv() {
  return static_cast<int>(QGuiApplication::keyboardModifiers().toInt());
}

//  Qt::KeyboardModifiers QGuiApplication::queryKeyboardModifiers()
extern "C" Q_DECL_EXPORT
int ritual_ZN15QGuiApplication22queryKeyboardModifiersEv() {
  return static_cast<int>(QGuiApplication::queryKeyboardModifiers().toInt());
}

//  Qt::MouseButtons QGuiApplication::mouseButtons()
extern "C" Q_DECL_EXPORT
int ritual_ZN15QGuiApplication12mouseButtonsEv() {
  return static_cast<int>(QGuiApplication::mouseButtons().toInt());
}

//  void QGuiApplication::setLayoutDirection(Qt::LayoutDirection direction)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGuiApplication18setLayoutDirectionEN2Qt15LayoutDirectionE(
    Qt::LayoutDirection direction) {
  QGuiApplication::setLayoutDirection(direction);
}

//  Qt::LayoutDirection QGuiApplication::layoutDirection()
extern "C" Q_DECL_EXPORT
Qt::LayoutDirection ritual_ZN15QGuiApplication15layoutDirectionEv() {
  return QGuiApplication::layoutDirection();
}

//  bool QGuiApplication::isRightToLeft()
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QGuiApplication13isRightToLeftEv() {
  return QGuiApplication::isRightToLeft();
}

//  bool QGuiApplication::isLeftToRight()
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QGuiApplication13isLeftToRightEv() {
  return QGuiApplication::isLeftToRight();
}

//  QStyleHints *QGuiApplication::styleHints()
extern "C" Q_DECL_EXPORT
QStyleHints *ritual_ZN15QGuiApplication10styleHintsEv() {
  return QGuiApplication::styleHints();
}

//  void QGuiApplication::setDesktopSettingsAware(bool on)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGuiApplication23setDesktopSettingsAwareEb(bool on) {
  QGuiApplication::setDesktopSettingsAware(on);
}

//  bool QGuiApplication::desktopSettingsAware()
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QGuiApplication20desktopSettingsAwareEv() {
  return QGuiApplication::desktopSettingsAware();
}

//  QInputMethod *QGuiApplication::inputMethod()
extern "C" Q_DECL_EXPORT
QInputMethod *ritual_ZN15QGuiApplication11inputMethodEv() {
  return QGuiApplication::inputMethod();
}


//  QFunctionPointer QGuiApplication::platformFunction(const QByteArray
//      &function)
extern "C" Q_DECL_EXPORT
void *ritual_ZN15QGuiApplication16platformFunctionERK10QByteArray(
    const QByteArray *function) {
  return reinterpret_cast<void *>(
      QGuiApplication::platformFunction(
          *function));
}

//  void QGuiApplication::setQuitOnLastWindowClosed(bool quit)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGuiApplication25setQuitOnLastWindowClosedEb(bool quit) {
  QGuiApplication::setQuitOnLastWindowClosed(quit);
}

//  bool QGuiApplication::quitOnLastWindowClosed()
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QGuiApplication22quitOnLastWindowClosedEv() {
  return QGuiApplication::quitOnLastWindowClosed();
}

//  Qt::ApplicationState QGuiApplication::applicationState()
extern "C" Q_DECL_EXPORT
Qt::ApplicationState ritual_ZN15QGuiApplication16applicationStateEv() {
  return QGuiApplication::applicationState();
}

//  void QGuiApplication::setHighDpiScaleFactorRoundingPolicy(Qt::HighDpiScal
//      eFactorRoundingPolicy policy)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGuiApplication35setHighDpiScaleFactorRoundingPolicyEN2Qt32HighDpiScaleFactorRoundingPolicyE(
    Qt::HighDpiScaleFactorRoundingPolicy policy) {
  QGuiApplication::setHighDpiScaleFactorRoundingPolicy(policy);
}

//  Qt::HighDpiScaleFactorRoundingPolicy
//      QGuiApplication::highDpiScaleFactorRoundingPolicy()
extern "C" Q_DECL_EXPORT
Qt::HighDpiScaleFactorRoundingPolicy ritual_ZN15QGuiApplication32highDpiScaleFactorRoundingPolicyEv() {
  return QGuiApplication::highDpiScaleFactorRoundingPolicy();
}

//  int QGuiApplication::exec()
extern "C" Q_DECL_EXPORT
int ritual_ZN15QGuiApplication4execEv() {
  return QGuiApplication::exec();
}

//  bool QGuiApplication::notify(QObject *a0, QEvent *a1)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QGuiApplication6notifyEP7QObjectP6QEvent(
    QGuiApplication *self,
    QObject *a0,
    QEvent *a1) {
  return self->notify(a0, a1);
}

#if !defined(QT_NO_SESSIONMANAGER)
//  bool QGuiApplication::isSessionRestored() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QGuiApplication17isSessionRestoredEv(
    const QGuiApplication *self) {
  return self->isSessionRestored();
}
#endif  // !defined(QT_NO_SESSIONMANAGER)

#if !defined(QT_NO_SESSIONMANAGER)
//  QString QGuiApplication::sessionId() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QGuiApplication9sessionIdEv(
    const QGuiApplication *self) {
  return new QString(self->sessionId());
}
#endif  // !defined(QT_NO_SESSIONMANAGER)

#if !defined(QT_NO_SESSIONMANAGER)
//  QString QGuiApplication::sessionKey() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QGuiApplication10sessionKeyEv(
    const QGuiApplication *self) {
  return new QString(self->sessionKey());
}
#endif  // !defined(QT_NO_SESSIONMANAGER)

#if !defined(QT_NO_SESSIONMANAGER)
//  bool QGuiApplication::isSavingSession() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QGuiApplication15isSavingSessionEv(
    const QGuiApplication *self) {
  return self->isSavingSession();
}
#endif  // !defined(QT_NO_SESSIONMANAGER)

//  void *QGuiApplication::resolveInterface(const char *name, int revision)
//      const
extern "C" Q_DECL_EXPORT
void *ritual_ZNK15QGuiApplication16resolveInterfaceEPKci(
    const QGuiApplication *self,
    const char *name,
    int revision) {
  return self->resolveInterface(name, revision);
}

//  void QGuiApplication::sync()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGuiApplication4syncEv() {
  QGuiApplication::sync();
}

//  void QGuiApplication::fontDatabaseChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGuiApplication19fontDatabaseChangedEv(
    QGuiApplication *self) {
  self->fontDatabaseChanged();
}

//  void QGuiApplication::screenAdded(QScreen *screen)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGuiApplication11screenAddedEP7QScreen(
    QGuiApplication *self,
    QScreen *screen) {
  self->screenAdded(screen);
}

//  void QGuiApplication::screenRemoved(QScreen *screen)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGuiApplication13screenRemovedEP7QScreen(
    QGuiApplication *self,
    QScreen *screen) {
  self->screenRemoved(screen);
}

//  void QGuiApplication::primaryScreenChanged(QScreen *screen)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGuiApplication20primaryScreenChangedEP7QScreen(
    QGuiApplication *self,
    QScreen *screen) {
  self->primaryScreenChanged(screen);
}

//  void QGuiApplication::lastWindowClosed()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGuiApplication16lastWindowClosedEv(QGuiApplication *self) {
  self->lastWindowClosed();
}

//  void QGuiApplication::focusObjectChanged(QObject *focusObject)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGuiApplication18focusObjectChangedEP7QObject(
    QGuiApplication *self,
    QObject *focusObject) {
  self->focusObjectChanged(focusObject);
}

//  void QGuiApplication::focusWindowChanged(QWindow *focusWindow)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGuiApplication18focusWindowChangedEP7QWindow(
    QGuiApplication *self,
    QWindow *focusWindow) {
  self->focusWindowChanged(focusWindow);
}

//  void QGuiApplication::applicationStateChanged(Qt::ApplicationState state)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGuiApplication23applicationStateChangedEN2Qt16ApplicationStateE(
    QGuiApplication *self,
    Qt::ApplicationState state) {
  self->applicationStateChanged(state);
}

//  void QGuiApplication::layoutDirectionChanged(Qt::LayoutDirection
//      direction)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGuiApplication22layoutDirectionChangedEN2Qt15LayoutDirectionE(
    QGuiApplication *self,
    Qt::LayoutDirection direction) {
  self->layoutDirectionChanged(direction);
}

#if !defined(QT_NO_SESSIONMANAGER)
//  void QGuiApplication::commitDataRequest(QSessionManager &sessionManager)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGuiApplication17commitDataRequestER15QSessionManager(
    QGuiApplication *self,
    QSessionManager *sessionManager) {
  self->commitDataRequest(*sessionManager);
}
#endif  // !defined(QT_NO_SESSIONMANAGER)

#if !defined(QT_NO_SESSIONMANAGER)
//  void QGuiApplication::saveStateRequest(QSessionManager &sessionManager)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGuiApplication16saveStateRequestER15QSessionManager(
    QGuiApplication *self,
    QSessionManager *sessionManager) {
  self->saveStateRequest(*sessionManager);
}
#endif  // !defined(QT_NO_SESSIONMANAGER)

//  void QGuiApplication::applicationDisplayNameChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGuiApplication29applicationDisplayNameChangedEv(
    QGuiApplication *self) {
  self->applicationDisplayNameChanged();
}

#if QT_DEPRECATED_SINCE(6, 0)
//  void QGuiApplication::paletteChanged(const QPalette &pal)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGuiApplication14paletteChangedERK8QPalette(
    QGuiApplication *self,
    const QPalette *pal) {
  self->paletteChanged(*pal);
}
#endif  // QT_DEPRECATED_SINCE(6, 0)

#if QT_DEPRECATED_SINCE(6, 0)
//  void QGuiApplication::fontChanged(const QFont &font)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QGuiApplication11fontChangedERK5QFont(
    QGuiApplication *self,
    const QFont *font) {
  self->fontChanged(*font);
}
#endif  // QT_DEPRECATED_SINCE(6, 0)

//  bool QGuiApplication::event(QEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_ZN15QGuiApplication5eventEP6QEvent(
    QGuiApplication *self,
    QEvent *a0) {
  return self->event(a0);
}

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)




//  a Python function taken by a CuteQGuiApplication, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGuiApplication(
    QGuiApplication *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGuiApplication *>(self)->take(key, call);
}

//  the method list moc wrote for QGuiApplication, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QGuiApplication() {
  return &QGuiApplication::staticMetaObject;
}

//  bool QGuiApplication::notify(QObject *a0, QEvent *a1)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN15QGuiApplication6notifyEP7QObjectP6QEvent(
    QGuiApplication *self,
    QObject *a0,
    QEvent *a1) {
  return self->QGuiApplication::notify(a0, a1);
}

//  bool QGuiApplication::event(QEvent *a0)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN15QGuiApplication5eventEP6QEvent(
    QGuiApplication *self,
    QEvent *a0) {
  return static_cast<OwnQGuiApplication *>(self)->OwnQGuiApplication::event(
      a0);
}

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
//  bool QGuiApplication::compressEvent(QEvent *a0, QObject *receiver,
//      QPostEventList *a2)
extern "C" Q_DECL_EXPORT
int ritual_own_ZN15QGuiApplication13compressEventEP6QEventP7QObjectP14QPostEventList(
    QGuiApplication *self,
    QEvent *,
    QObject *receiver,
    QPostEventList *a2) {
  //  Asked by the function of Python 'compressEvent' asked, of the event it
  //  was asked about: 1 where Qt compressed and deleted it, 0 where not, and
  //  2 where this thread is not asked about this list, or the event is over.
  CuteOpenPosts *open = CuteOpenPosts::current;
  if (!open || open->list != a2 || open->over) return 2;
  a2->mutex.lock();
  const bool given = static_cast<OwnQGuiApplication *>(self)->OwnQGuiApplication::compressEvent(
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
//      *QGuiApplication::nativeInterface<QNativeInterface::QX11Application>()
//      const
extern "C" Q_DECL_EXPORT
QNativeInterface::QX11Application *ritual_ZNK15QGuiApplication15nativeInterfaceIN16QNativeInterface15QX11ApplicationENS1_7Private15NativeInterfaceIS2_EES_Lb1EEEPT_v(
    const QGuiApplication *self) {
  return self->nativeInterface<QNativeInterface::QX11Application>();
}
#endif  // QT_CONFIG(xcb)

#if QT_CONFIG(wayland)
//  QNativeInterface::QWaylandApplication
//      *QGuiApplication::nativeInterface<QNativeInterface::QWaylandApplication>()
//      const
extern "C" Q_DECL_EXPORT
QNativeInterface::QWaylandApplication *ritual_ZNK15QGuiApplication15nativeInterfaceIN16QNativeInterface19QWaylandApplicationENS1_7Private15NativeInterfaceIS2_EES_Lb1EEEPT_v(
    const QGuiApplication *self) {
  return self->nativeInterface<QNativeInterface::QWaylandApplication>();
}
#endif  // QT_CONFIG(wayland)

//  static QPlatformNativeInterface
//      *QGuiApplication::platformNativeInterface()
//  Added by hand on 2026-12-15: QPlatformNativeInterface is an eldritch
//  class, which Qt hands out here.
extern "C" Q_DECL_EXPORT
QPlatformNativeInterface *ritual_cute_gui_application_native_interface() {
  return QGuiApplication::platformNativeInterface();
}
