//  Written by dev_tooling.RitualGenerator from the records of QtWebEngineWid
//  gets/6.12.0/QtWebEngineWidgets/private/qwebenginenotificationpresenter_p.
//  h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtWebEngineWidgets/QtWebEngineWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineWidgets/6.12.0/QtWebEngineWidgets/private/qwebenginenotificationpresenter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWebEngineWidgets/private/qwebenginenotificationpresenter_p.h>
#include <QtWidgets/QApplication>
#include <QtWidgets/QSystemTrayIcon>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtwebengine/src/webenginewidgets/api/qwebenginenotificationpresenter.cpp, line 56, as _ZN28DefaultNotificationPresenter17closeNotificationEv
inline void DefaultNotificationPresenter::closeNotification()
{
#if QT_CONFIG(systemtrayicon)
    const QWebEngineNotification *canceled = static_cast<const QWebEngineNotification *>(QObject::sender());
    if (m_systemTrayIcon && canceled->matches(m_activeNotification.get()))
        m_systemTrayIcon->hide();
#endif
}

//  from ../qtwebengine/src/webenginewidgets/api/qwebenginenotificationpresenter.cpp, line 24, as _ZN28DefaultNotificationPresenter4showESt10unique_ptrI22QWebEngineNotificationSt14default_deleteIS1_EE
inline void DefaultNotificationPresenter::show(std::unique_ptr<QWebEngineNotification> notification)
{
    Q_ASSERT(notification);
    if (m_activeNotification) {
        m_activeNotification->close();
        m_activeNotification->disconnect(this);
    }

    m_activeNotification = std::move(notification);

#if QT_CONFIG(systemtrayicon)
    if (m_activeNotification && m_systemTrayIcon) {
        m_systemTrayIcon->setIcon(qApp->windowIcon());
        m_systemTrayIcon->show();
        QImage notificationIconImage = m_activeNotification->icon();
        m_notificationIcon = QIcon(QPixmap::fromImage(std::move(notificationIconImage), Qt::NoFormatConversion));
        if (!m_notificationIcon.isNull())
            m_systemTrayIcon->showMessage(m_activeNotification->title(), m_activeNotification->message(), m_notificationIcon);
        else
            m_systemTrayIcon->showMessage(m_activeNotification->title(), m_activeNotification->message());
        m_activeNotification->show();
        connect(m_activeNotification.get(), &QWebEngineNotification::closed, this, &DefaultNotificationPresenter::closeNotification);
    }
#endif
}
//  -----------------------------------------------------------------------

//  A DefaultNotificationPresenter that Python can take functions over in. Every DefaultNotificationPresenter
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteDefaultNotificationPresenterCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteDefaultNotificationPresenterCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteDefaultNotificationPresenterCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteDefaultNotificationPresenterCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteDefaultNotificationPresenterCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteDefaultNotificationPresenterCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteDefaultNotificationPresenterCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteDefaultNotificationPresenter : public DefaultNotificationPresenter {
public:
  using DefaultNotificationPresenter::DefaultNotificationPresenter;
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
      CuteDefaultNotificationPresenterCall0 call = reinterpret_cast<CuteDefaultNotificationPresenterCall0>(taken[0]);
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
      CuteDefaultNotificationPresenterCall1 call = reinterpret_cast<CuteDefaultNotificationPresenterCall1>(taken[1]);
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
      CuteDefaultNotificationPresenterCall2 call = reinterpret_cast<CuteDefaultNotificationPresenterCall2>(taken[2]);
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
      CuteDefaultNotificationPresenterCall3 call = reinterpret_cast<CuteDefaultNotificationPresenterCall3>(taken[3]);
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
      CuteDefaultNotificationPresenterCall4 call = reinterpret_cast<CuteDefaultNotificationPresenterCall4>(taken[4]);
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
      CuteDefaultNotificationPresenterCall5 call = reinterpret_cast<CuteDefaultNotificationPresenterCall5>(taken[5]);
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
      CuteDefaultNotificationPresenterCall6 call = reinterpret_cast<CuteDefaultNotificationPresenterCall6>(taken[6]);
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
    return cuteClassMeta ? cuteClassMeta : DefaultNotificationPresenter::metaObject();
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
    return DefaultNotificationPresenter::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *DefaultNotificationPresenter::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK28DefaultNotificationPresenter10metaObjectEv(
    const DefaultNotificationPresenter *self) {
  return self->metaObject();
}

//  void *DefaultNotificationPresenter::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN28DefaultNotificationPresenter11qt_metacastEPKc(
    DefaultNotificationPresenter *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int DefaultNotificationPresenter::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN28DefaultNotificationPresenter11qt_metacallEN11QMetaObject4CallEiPPv(
    DefaultNotificationPresenter *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  DefaultNotificationPresenter::~DefaultNotificationPresenter()
extern "C" Q_DECL_EXPORT
void ritual_ZN28DefaultNotificationPresenterD1Ev(
    DefaultNotificationPresenter *self) {
  delete self;
}

//  void DefaultNotificationPresenter::messageClicked()
extern "C" Q_DECL_EXPORT
void ritual_ZN28DefaultNotificationPresenter14messageClickedEv(
    DefaultNotificationPresenter *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "DefaultNotificationPresenter")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "messageClicked()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "messageClicked()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void DefaultNotificationPresenter::closeNotification()
extern "C" Q_DECL_EXPORT
void ritual_ZN28DefaultNotificationPresenter17closeNotificationEv(
    DefaultNotificationPresenter *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "DefaultNotificationPresenter")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "closeNotification()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "closeNotification()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  a Python function taken by a CuteDefaultNotificationPresenter, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_DefaultNotificationPresenter(
    DefaultNotificationPresenter *self,
    const char *key,
    void *call) {
  return static_cast<CuteDefaultNotificationPresenter *>(self)->take(key, call);
}

//  the method list moc wrote for DefaultNotificationPresenter, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_DefaultNotificationPresenter() {
  return &DefaultNotificationPresenter::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qicon.h>

//  reads the data member QSystemTrayIcon *
//      DefaultNotificationPresenter::m_systemTrayIcon
extern "C" Q_DECL_EXPORT
QSystemTrayIcon *ritual_get_28DefaultNotificationPresenter16m_systemTrayIcon(
    DefaultNotificationPresenter *self) {
  return self->m_systemTrayIcon;
}

//  writes the data member QSystemTrayIcon *
//      DefaultNotificationPresenter::m_systemTrayIcon
extern "C" Q_DECL_EXPORT
void ritual_set_28DefaultNotificationPresenter16m_systemTrayIcon(
    DefaultNotificationPresenter *self,
    QSystemTrayIcon *value) {
  self->m_systemTrayIcon = value;
}

//  reads the data member QIcon
//      DefaultNotificationPresenter::m_notificationIcon
extern "C" Q_DECL_EXPORT
QIcon *ritual_get_28DefaultNotificationPresenter18m_notificationIcon(
    DefaultNotificationPresenter *self) {
  return &self->m_notificationIcon;
}

//  writes the data member QIcon
//      DefaultNotificationPresenter::m_notificationIcon
extern "C" Q_DECL_EXPORT
void ritual_set_28DefaultNotificationPresenter18m_notificationIcon(
    DefaultNotificationPresenter *self,
    const QIcon *value) {
  self->m_notificationIcon = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtWebEngineCore/qwebenginenotification.h>

//  void DefaultNotificationPresenter::show(std::unique_ptr<QWebEngineNotific
//      ation> notification)
extern "C" Q_DECL_EXPORT
void ritual_ZN28DefaultNotificationPresenter4showESt10unique_ptrI22QWebEngineNotificationSt14default_deleteIS1_EE(
    DefaultNotificationPresenter *self,
    QWebEngineNotification *notification) {
  self->show(std::unique_ptr<QWebEngineNotification>(notification));
}
