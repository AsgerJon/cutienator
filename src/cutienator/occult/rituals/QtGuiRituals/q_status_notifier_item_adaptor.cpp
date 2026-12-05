//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qstatusnotifieritemadaptor_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(systemtrayicon) && 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
#if QT_CONFIG(systemtrayicon)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qstatusnotifieritemadaptor_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtDBus/qdbusextratypes.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qdbustraytypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef QT_NO_SYSTEMTRAYICON
#include <QtGui/private/qdbustraytypes_p.h>
#include <QDBusConnection>
#include <QDBusMetaType>
#include <QtGui/QImage>
#include <QtGui/QIcon>
#include <QtGui/QIconEngine>
#include <QtGui/QImage>
#include <QtGui/QPixmap>
#include <QtCore/QDebug>
#include <QtCore/QtEndian>
#include <QtGui/QPainter>
#include <QtGui/QGuiApplication>
#include <QtGui/qpa/qplatformmenu.h>
#include <QtGui/private/qdbusplatformmenu_p.h>
#include <QtGui/private/qicon_p.h>
#endif
#include <QtGui/private/qstatusnotifieritemadaptor_p.h>
#ifndef QT_NO_SYSTEMTRAYICON
#include <QtCore/QLoggingCategory>
#include <QtCore/QCoreApplication>
#include <QtGui/private/qdbustrayicon_p.h>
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

//  from src/gui/platform/unix/dbustray/qstatusnotifieritemadaptor.cpp, line 40, as _ZNK26QStatusNotifierItemAdaptor17attentionIconNameEv
#if !defined(QT_NO_SYSTEMTRAYICON)
inline QString QStatusNotifierItemAdaptor::attentionIconName() const
{
    return m_trayIcon->attentionIconName();
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/gui/platform/unix/dbustray/qstatusnotifieritemadaptor.cpp, line 50, as _ZNK26QStatusNotifierItemAdaptor18attentionMovieNameEv
#if !defined(QT_NO_SYSTEMTRAYICON)
inline QString QStatusNotifierItemAdaptor::attentionMovieName() const
{
    return QString();
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/gui/platform/unix/dbustray/qstatusnotifieritemadaptor.cpp, line 55, as _ZNK26QStatusNotifierItemAdaptor8categoryEv
#if !defined(QT_NO_SYSTEMTRAYICON)
inline QString QStatusNotifierItemAdaptor::category() const
{
    return m_trayIcon->category();
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/gui/platform/unix/dbustray/qstatusnotifieritemadaptor.cpp, line 60, as _ZNK26QStatusNotifierItemAdaptor8iconNameEv
#if !defined(QT_NO_SYSTEMTRAYICON)
inline QString QStatusNotifierItemAdaptor::iconName() const
{
    return m_trayIcon->iconName();
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/gui/platform/unix/dbustray/qstatusnotifieritemadaptor.cpp, line 70, as _ZNK26QStatusNotifierItemAdaptor2idEv
#if !defined(QT_NO_SYSTEMTRAYICON)
inline QString QStatusNotifierItemAdaptor::id() const
{
    // from the API docs: "a name that should be unique for this application and
    // consistent between sessions, such as the application name itself"
    return QCoreApplication::applicationName();
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/gui/platform/unix/dbustray/qstatusnotifieritemadaptor.cpp, line 77, as _ZNK26QStatusNotifierItemAdaptor10itemIsMenuEv
#if !defined(QT_NO_SYSTEMTRAYICON)
inline bool QStatusNotifierItemAdaptor::itemIsMenu() const
{
    // From KDE docs: if this is true, the item only supports the context menu,
    // so the visualization should prefer sending ContextMenu() instead of Activate().
    // But QSystemTrayIcon doesn't have such a setting: it will emit activated()
    // and the application is free to use it or ignore it; we don't know whether it will.
    return false;
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/gui/platform/unix/dbustray/qstatusnotifieritemadaptor.cpp, line 86, as _ZNK26QStatusNotifierItemAdaptor4menuEv
#if !defined(QT_NO_SYSTEMTRAYICON)
inline QDBusObjectPath QStatusNotifierItemAdaptor::menu() const
{
    return QDBusObjectPath(m_trayIcon->menu() ? "/MenuBar" : "/NO_DBUSMENU");
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/gui/platform/unix/dbustray/qstatusnotifieritemadaptor.cpp, line 91, as _ZNK26QStatusNotifierItemAdaptor15overlayIconNameEv
#if !defined(QT_NO_SYSTEMTRAYICON)
inline QString QStatusNotifierItemAdaptor::overlayIconName() const
{
    return QString();
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/gui/platform/unix/dbustray/qstatusnotifieritemadaptor.cpp, line 96, as _ZNK26QStatusNotifierItemAdaptor17overlayIconPixmapEv
#if !defined(QT_NO_SYSTEMTRAYICON)
inline QXdgDBusImageVector QStatusNotifierItemAdaptor::overlayIconPixmap() const
{
    QXdgDBusImageVector ret; // empty vector
    return ret;
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/gui/platform/unix/dbustray/qstatusnotifieritemadaptor.cpp, line 102, as _ZNK26QStatusNotifierItemAdaptor6statusEv
#if !defined(QT_NO_SYSTEMTRAYICON)
inline QString QStatusNotifierItemAdaptor::status() const
{
    return m_trayIcon->status();
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/gui/platform/unix/dbustray/qstatusnotifieritemadaptor.cpp, line 107, as _ZNK26QStatusNotifierItemAdaptor5titleEv
#if !defined(QT_NO_SYSTEMTRAYICON)
inline QString QStatusNotifierItemAdaptor::title() const
{
    // Shown e.g. when the icon is hidden, in the popup showing all hidden items.
    // Since QSystemTrayIcon doesn't have this property, the application name
    // is the best information we have available.
    return QCoreApplication::applicationName();
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/gui/platform/unix/dbustray/qstatusnotifieritemadaptor.cpp, line 115, as _ZNK26QStatusNotifierItemAdaptor7toolTipEv
#if !defined(QT_NO_SYSTEMTRAYICON)
inline QXdgDBusToolTipStruct QStatusNotifierItemAdaptor::toolTip() const
{
    QXdgDBusToolTipStruct ret;
    if (m_trayIcon->isRequestingAttention()) {
        ret.title = m_trayIcon->attentionTitle();
        ret.subTitle = m_trayIcon->attentionMessage();
        ret.icon = m_trayIcon->attentionIconName();
    } else {
        ret.title = m_trayIcon->tooltip();
    }
    return ret;
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/gui/platform/unix/dbustray/qdbustraytypes.cpp, line 27, as local:qdbustraytypes.cpp:IconSizeLimit
#if !defined(QT_NO_SYSTEMTRAYICON)
QT_IMPL_METATYPE_EXTERN(QXdgDBusImageStruct)
QT_IMPL_METATYPE_EXTERN(QXdgDBusImageVector)
QT_IMPL_METATYPE_EXTERN(QXdgDBusToolTipStruct)

static const int IconSizeLimit = 64;
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/gui/platform/unix/dbustray/qdbustraytypes.cpp, line 32, as local:qdbustraytypes.cpp:IconNormalSmallSize
#if !defined(QT_NO_SYSTEMTRAYICON)
static const int IconNormalSmallSize = 22;
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/gui/platform/unix/dbustray/qdbustraytypes.cpp, line 33, as local:qdbustraytypes.cpp:IconNormalMediumSize
#if !defined(QT_NO_SYSTEMTRAYICON)
static const int IconNormalMediumSize = 64;
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/gui/platform/unix/dbustray/qdbustraytypes.cpp, line 35, as _Z25iconToQXdgDBusImageVectorRK5QIcon
#if !defined(QT_NO_SYSTEMTRAYICON)
inline QXdgDBusImageVector iconToQXdgDBusImageVector(const QIcon &icon)
{
    QXdgDBusImageVector ret;
    if (icon.isNull())
        return ret;
    QIconEngine *engine = const_cast<QIcon &>(icon).data_ptr()->engine;
    QList<QSize> sizes = engine->availableSizes(QIcon::Normal, QIcon::Off);

    // Omit any size larger than 64 px, to save D-Bus bandwidth;
    // ensure that 22px or smaller exists, because it's a common size;
    // and ensure that something between 22px and 64px exists, for better scaling to other sizes.
    bool hasSmallIcon = false;
    bool hasMediumIcon = false;
    QList<QSize> toRemove;
    for (const QSize &size : std::as_const(sizes)) {
        int maxSize = qMax(size.width(), size.height());
        if (maxSize <= IconNormalSmallSize)
            hasSmallIcon = true;
        else if (maxSize <= IconNormalMediumSize)
            hasMediumIcon = true;
        else if (maxSize > IconSizeLimit)
            toRemove << size;
    }
    for (const QSize &size : std::as_const(toRemove))
        sizes.removeOne(size);
    if (!hasSmallIcon)
        sizes.append(QSize(IconNormalSmallSize, IconNormalSmallSize));
    if (!hasMediumIcon)
        sizes.append(QSize(IconNormalMediumSize, IconNormalMediumSize));

    ret.reserve(sizes.size());
    for (const QSize &size : std::as_const(sizes)) {
        // Protocol specifies ARGB32 format in network byte order
        QImage im = engine->pixmap(size, QIcon::Normal, QIcon::Off).toImage().convertToFormat(QImage::Format_ARGB32);
        // letterbox if necessary to make it square
        if (im.height() != im.width()) {
            int maxSize = qMax(im.width(), im.height());
            QImage padded(maxSize, maxSize, QImage::Format_ARGB32);
            padded.fill(Qt::transparent);
            QPainter painter(&padded);
            painter.drawImage((maxSize - im.width()) / 2, (maxSize - im.height()) / 2, im);
            im = padded;
        }
        // copy and endian-convert
        QXdgDBusImageStruct kim(im.width(), im.height());
        qToBigEndian<quint32>(im.constBits(), im.width() * im.height(), kim.data.data());

        ret << kim;
    }
    return ret;
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/gui/platform/unix/dbustray/qstatusnotifieritemadaptor.cpp, line 45, as _ZNK26QStatusNotifierItemAdaptor19attentionIconPixmapEv
#if !defined(QT_NO_SYSTEMTRAYICON)
inline QXdgDBusImageVector QStatusNotifierItemAdaptor::attentionIconPixmap() const
{
    return iconToQXdgDBusImageVector(m_trayIcon->attentionIcon());
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  from src/gui/platform/unix/dbustray/qstatusnotifieritemadaptor.cpp, line 65, as _ZNK26QStatusNotifierItemAdaptor10iconPixmapEv
#if !defined(QT_NO_SYSTEMTRAYICON)
inline QXdgDBusImageVector QStatusNotifierItemAdaptor::iconPixmap() const
{
    return iconToQXdgDBusImageVector(m_trayIcon->icon());
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)
//  -----------------------------------------------------------------------

//  A QStatusNotifierItemAdaptor that Python can take functions over in. Every QStatusNotifierItemAdaptor
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQStatusNotifierItemAdaptorCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQStatusNotifierItemAdaptorCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQStatusNotifierItemAdaptorCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQStatusNotifierItemAdaptorCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQStatusNotifierItemAdaptorCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQStatusNotifierItemAdaptorCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQStatusNotifierItemAdaptorCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQStatusNotifierItemAdaptor : public QStatusNotifierItemAdaptor {
public:
  using QStatusNotifierItemAdaptor::QStatusNotifierItemAdaptor;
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
      int handled = 0;
      CuteQStatusNotifierItemAdaptorCall0 call = reinterpret_cast<CuteQStatusNotifierItemAdaptorCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQStatusNotifierItemAdaptorCall1 call = reinterpret_cast<CuteQStatusNotifierItemAdaptorCall1>(taken[1]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQStatusNotifierItemAdaptorCall2 call = reinterpret_cast<CuteQStatusNotifierItemAdaptorCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQStatusNotifierItemAdaptorCall3 call = reinterpret_cast<CuteQStatusNotifierItemAdaptorCall3>(taken[3]);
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
      CuteQStatusNotifierItemAdaptorCall4 call = reinterpret_cast<CuteQStatusNotifierItemAdaptorCall4>(taken[4]);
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
      CuteQStatusNotifierItemAdaptorCall5 call = reinterpret_cast<CuteQStatusNotifierItemAdaptorCall5>(taken[5]);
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
      CuteQStatusNotifierItemAdaptorCall6 call = reinterpret_cast<CuteQStatusNotifierItemAdaptorCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : QStatusNotifierItemAdaptor::metaObject();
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
    return QStatusNotifierItemAdaptor::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QStatusNotifierItemAdaptor::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK26QStatusNotifierItemAdaptor10metaObjectEv(
    const QStatusNotifierItemAdaptor *self) {
  return self->metaObject();
}

//  void *QStatusNotifierItemAdaptor::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN26QStatusNotifierItemAdaptor11qt_metacastEPKc(
    QStatusNotifierItemAdaptor *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QStatusNotifierItemAdaptor::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN26QStatusNotifierItemAdaptor11qt_metacallEN11QMetaObject4CallEiPPv(
    QStatusNotifierItemAdaptor *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QStatusNotifierItemAdaptor::~QStatusNotifierItemAdaptor()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QStatusNotifierItemAdaptorD1Ev(
    QStatusNotifierItemAdaptor *self) {
  delete self;
}

#if !defined(QT_NO_SYSTEMTRAYICON)
//  QString QStatusNotifierItemAdaptor::attentionIconName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK26QStatusNotifierItemAdaptor17attentionIconNameEv(
    const QStatusNotifierItemAdaptor *self) {
  return new QString(self->attentionIconName());
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

#if !defined(QT_NO_SYSTEMTRAYICON)
//  QString QStatusNotifierItemAdaptor::attentionMovieName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK26QStatusNotifierItemAdaptor18attentionMovieNameEv(
    const QStatusNotifierItemAdaptor *self) {
  return new QString(self->attentionMovieName());
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

#if !defined(QT_NO_SYSTEMTRAYICON)
//  QString QStatusNotifierItemAdaptor::category() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK26QStatusNotifierItemAdaptor8categoryEv(
    const QStatusNotifierItemAdaptor *self) {
  return new QString(self->category());
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

#if !defined(QT_NO_SYSTEMTRAYICON)
//  QString QStatusNotifierItemAdaptor::iconName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK26QStatusNotifierItemAdaptor8iconNameEv(
    const QStatusNotifierItemAdaptor *self) {
  return new QString(self->iconName());
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

#if !defined(QT_NO_SYSTEMTRAYICON)
//  QString QStatusNotifierItemAdaptor::id() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK26QStatusNotifierItemAdaptor2idEv(
    const QStatusNotifierItemAdaptor *self) {
  return new QString(self->id());
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

#if !defined(QT_NO_SYSTEMTRAYICON)
//  bool QStatusNotifierItemAdaptor::itemIsMenu() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK26QStatusNotifierItemAdaptor10itemIsMenuEv(
    const QStatusNotifierItemAdaptor *self) {
  return self->itemIsMenu();
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

#if !defined(QT_NO_SYSTEMTRAYICON)
//  QDBusObjectPath QStatusNotifierItemAdaptor::menu() const
extern "C" Q_DECL_EXPORT
QDBusObjectPath *ritual_ZNK26QStatusNotifierItemAdaptor4menuEv(
    const QStatusNotifierItemAdaptor *self) {
  return new QDBusObjectPath(self->menu());
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

#if !defined(QT_NO_SYSTEMTRAYICON)
//  QString QStatusNotifierItemAdaptor::overlayIconName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK26QStatusNotifierItemAdaptor15overlayIconNameEv(
    const QStatusNotifierItemAdaptor *self) {
  return new QString(self->overlayIconName());
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

#if !defined(QT_NO_SYSTEMTRAYICON)
//  QXdgDBusImageVector QStatusNotifierItemAdaptor::overlayIconPixmap() const
extern "C" Q_DECL_EXPORT
QList<QXdgDBusImageStruct> *ritual_ZNK26QStatusNotifierItemAdaptor17overlayIconPixmapEv(
    const QStatusNotifierItemAdaptor *self) {
  return new QList<QXdgDBusImageStruct>(self->overlayIconPixmap());
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

#if !defined(QT_NO_SYSTEMTRAYICON)
//  QString QStatusNotifierItemAdaptor::status() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK26QStatusNotifierItemAdaptor6statusEv(
    const QStatusNotifierItemAdaptor *self) {
  return new QString(self->status());
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

#if !defined(QT_NO_SYSTEMTRAYICON)
//  QString QStatusNotifierItemAdaptor::title() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK26QStatusNotifierItemAdaptor5titleEv(
    const QStatusNotifierItemAdaptor *self) {
  return new QString(self->title());
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

#if !defined(QT_NO_SYSTEMTRAYICON)
//  QXdgDBusToolTipStruct QStatusNotifierItemAdaptor::toolTip() const
extern "C" Q_DECL_EXPORT
QXdgDBusToolTipStruct *ritual_ZNK26QStatusNotifierItemAdaptor7toolTipEv(
    const QStatusNotifierItemAdaptor *self) {
  return new QXdgDBusToolTipStruct(self->toolTip());
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

//  void QStatusNotifierItemAdaptor::Activate(int x, int y)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QStatusNotifierItemAdaptor8ActivateEii(
    QStatusNotifierItemAdaptor *self,
    int x,
    int y) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QStatusNotifierItemAdaptor")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "Activate(int,int)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "Activate(int,int)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&x)),
      const_cast<void *>(static_cast<const void *>(&y)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QStatusNotifierItemAdaptor::ContextMenu(int x, int y)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QStatusNotifierItemAdaptor11ContextMenuEii(
    QStatusNotifierItemAdaptor *self,
    int x,
    int y) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QStatusNotifierItemAdaptor")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "ContextMenu(int,int)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "ContextMenu(int,int)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&x)),
      const_cast<void *>(static_cast<const void *>(&y)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QStatusNotifierItemAdaptor::ProvideXdgActivationToken(const QString
//      &token)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QStatusNotifierItemAdaptor25ProvideXdgActivationTokenERK7QString(
    QStatusNotifierItemAdaptor *self,
    const QString *token) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QStatusNotifierItemAdaptor")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "ProvideXdgActivationToken(const QString &)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "ProvideXdgActivationToken(const QString &)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(token)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QStatusNotifierItemAdaptor::Scroll(int delta, const QString
//      &orientation)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QStatusNotifierItemAdaptor6ScrollEiRK7QString(
    QStatusNotifierItemAdaptor *self,
    int delta,
    const QString *orientation) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QStatusNotifierItemAdaptor")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "Scroll(int,const QString &)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "Scroll(int,const QString &)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&delta)),
      const_cast<void *>(static_cast<const void *>(orientation)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QStatusNotifierItemAdaptor::SecondaryActivate(int x, int y)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QStatusNotifierItemAdaptor17SecondaryActivateEii(
    QStatusNotifierItemAdaptor *self,
    int x,
    int y) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QStatusNotifierItemAdaptor")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "SecondaryActivate(int,int)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "SecondaryActivate(int,int)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&x)),
      const_cast<void *>(static_cast<const void *>(&y)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QStatusNotifierItemAdaptor::NewAttentionIcon()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QStatusNotifierItemAdaptor16NewAttentionIconEv(
    QStatusNotifierItemAdaptor *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QStatusNotifierItemAdaptor")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "NewAttentionIcon()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "NewAttentionIcon()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QStatusNotifierItemAdaptor::NewIcon()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QStatusNotifierItemAdaptor7NewIconEv(
    QStatusNotifierItemAdaptor *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QStatusNotifierItemAdaptor")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "NewIcon()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "NewIcon()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QStatusNotifierItemAdaptor::NewOverlayIcon()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QStatusNotifierItemAdaptor14NewOverlayIconEv(
    QStatusNotifierItemAdaptor *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QStatusNotifierItemAdaptor")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "NewOverlayIcon()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "NewOverlayIcon()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QStatusNotifierItemAdaptor::NewMenu()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QStatusNotifierItemAdaptor7NewMenuEv(
    QStatusNotifierItemAdaptor *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QStatusNotifierItemAdaptor")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "NewMenu()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "NewMenu()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QStatusNotifierItemAdaptor::NewStatus(const QString &status)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QStatusNotifierItemAdaptor9NewStatusERK7QString(
    QStatusNotifierItemAdaptor *self,
    const QString *status) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QStatusNotifierItemAdaptor")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "NewStatus(const QString &)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "NewStatus(const QString &)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(status)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QStatusNotifierItemAdaptor::NewTitle()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QStatusNotifierItemAdaptor8NewTitleEv(
    QStatusNotifierItemAdaptor *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QStatusNotifierItemAdaptor")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "NewTitle()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "NewTitle()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QStatusNotifierItemAdaptor::NewToolTip()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QStatusNotifierItemAdaptor10NewToolTipEv(
    QStatusNotifierItemAdaptor *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QStatusNotifierItemAdaptor")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "NewToolTip()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "NewToolTip()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  a Python function taken by a CuteQStatusNotifierItemAdaptor, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QStatusNotifierItemAdaptor(
    QStatusNotifierItemAdaptor *self,
    const char *key,
    void *call) {
  return static_cast<CuteQStatusNotifierItemAdaptor *>(self)->take(key, call);
}

//  the method list moc wrote for QStatusNotifierItemAdaptor, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QStatusNotifierItemAdaptor() {
  return &QStatusNotifierItemAdaptor::staticMetaObject;
}

#endif  // QT_CONFIG(systemtrayicon)
#endif  // QT_CONFIG(systemtrayicon) && 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(systemtrayicon) && 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
#if QT_CONFIG(systemtrayicon)

//  reads the data member QDBusTrayIcon *
//      QStatusNotifierItemAdaptor::m_trayIcon
extern "C" Q_DECL_EXPORT
QDBusTrayIcon *ritual_get_26QStatusNotifierItemAdaptor10m_trayIcon(
    QStatusNotifierItemAdaptor *self) {
  return self->m_trayIcon;
}

//  writes the data member QDBusTrayIcon *
//      QStatusNotifierItemAdaptor::m_trayIcon
extern "C" Q_DECL_EXPORT
void ritual_set_26QStatusNotifierItemAdaptor10m_trayIcon(
    QStatusNotifierItemAdaptor *self,
    QDBusTrayIcon *value) {
  self->m_trayIcon = value;
}

#endif  // QT_CONFIG(systemtrayicon)
#endif  // QT_CONFIG(systemtrayicon) && 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(systemtrayicon) && 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
#if QT_CONFIG(systemtrayicon)

#if !defined(QT_NO_SYSTEMTRAYICON)
//  QXdgDBusImageVector QStatusNotifierItemAdaptor::attentionIconPixmap()
//      const
extern "C" Q_DECL_EXPORT
QList<QXdgDBusImageStruct> *ritual_ZNK26QStatusNotifierItemAdaptor19attentionIconPixmapEv(
    const QStatusNotifierItemAdaptor *self) {
  return new QList<QXdgDBusImageStruct>(self->attentionIconPixmap());
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

#if !defined(QT_NO_SYSTEMTRAYICON)
//  QXdgDBusImageVector QStatusNotifierItemAdaptor::iconPixmap() const
extern "C" Q_DECL_EXPORT
QList<QXdgDBusImageStruct> *ritual_ZNK26QStatusNotifierItemAdaptor10iconPixmapEv(
    const QStatusNotifierItemAdaptor *self) {
  return new QList<QXdgDBusImageStruct>(self->iconPixmap());
}
#endif  // !defined(QT_NO_SYSTEMTRAYICON)

#endif  // QT_CONFIG(systemtrayicon)
#endif  // QT_CONFIG(systemtrayicon) && 1 && defined(Q_OS_UNIX) && (QT_CONFIG(xcb) || !defined(Q_OS_MACOS)) && (QT_CONFIG(xcb) || !(defined(Q_OS_IOS) || defined(Q_OS_TVOS) || defined(Q_OS_VISIONOS)))
