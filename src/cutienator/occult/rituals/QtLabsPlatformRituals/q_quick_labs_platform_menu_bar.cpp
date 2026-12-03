//  Written by dev_tooling.RitualGenerator from the records of QtLabsPlatform
//  /6.12.0/QtLabsPlatform/private/qquicklabsplatformmenubar_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtLabsPlatform/QtLabsPlatform>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLabsPlatform/6.12.0/QtLabsPlatform/private/qquicklabsplatformmenubar_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetaobject.h>
#include <cstring>
#include <QtQml/QQmlListProperty>
#include <QtCore/QObject>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qloggingcategory.h>
#include <QtLabsPlatform/private/qquicklabsplatformmenubar_p.h>
#include <QtLabsPlatform/private/qquicklabsplatformmenu_p.h>
#include <QtCore/qloggingcategory.h>
#include <QtGui/qpa/qplatformmenu.h>
#include <QtGui/qpa/qplatformtheme.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtQuick/qquickwindow.h>
#include <QtQuick/qquickitem.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformmenu.cpp, line 133, as _Z19qtLabsPlatformMenusv
inline const QLoggingCategory &qtLabsPlatformMenus()
{
    static const QLoggingCategory category("qt.labs.platform.menus");
    return category;
}

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformmenu.cpp, line 293, as _ZN22QQuickLabsPlatformMenu10setMenuBarEP25QQuickLabsPlatformMenuBar
inline void QQuickLabsPlatformMenu::setMenuBar(QQuickLabsPlatformMenuBar *menuBar)
{
    if (m_menuBar == menuBar)
        return;

    m_menuBar = menuBar;
    destroy();
    emit menuBarChanged();
}

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformmenubar.cpp, line 218, as _ZN25QQuickLabsPlatformMenuBar10classBeginEv
inline void QQuickLabsPlatformMenuBar::classBegin()
{
}

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformmenubar.cpp, line 201, as _ZN25QQuickLabsPlatformMenuBar5clearEv
inline void QQuickLabsPlatformMenuBar::clear()
{
    if (m_menus.isEmpty())
        return;

    for (QQuickLabsPlatformMenu *menu : std::as_const(m_menus)) {
        m_data.removeOne(menu);
        if (m_handle)
            m_handle->removeMenu(menu->handle());
        menu->setMenuBar(nullptr);
        delete menu;
    }

    m_menus.clear();
    emit menusChanged();
}

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformmenubar.cpp, line 154, as _ZN25QQuickLabsPlatformMenuBar7addMenuEP22QQuickLabsPlatformMenu
inline void QQuickLabsPlatformMenuBar::addMenu(QQuickLabsPlatformMenu *menu)
{
    insertMenu(m_menus.size(), menu);
}

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformmenubar.cpp, line 222, as _ZN25QQuickLabsPlatformMenuBar17componentCompleteEv
inline void QQuickLabsPlatformMenuBar::componentComplete()
{
    m_complete = true;
    for (QQuickLabsPlatformMenu *menu : std::as_const(m_menus))
        menu->sync();
    if (!m_window)
        setWindow(findWindow());
}

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformmenubar.cpp, line 164, as _ZN25QQuickLabsPlatformMenuBar10insertMenuEiP22QQuickLabsPlatformMenu
inline void QQuickLabsPlatformMenuBar::insertMenu(int index, QQuickLabsPlatformMenu *menu)
{
    if (!menu || m_menus.contains(menu))
        return;

    QQuickLabsPlatformMenu *before = m_menus.value(index);
    m_menus.insert(index, menu);
    m_data.append(menu);
    menu->setMenuBar(this);
    if (m_handle)
        m_handle->insertMenu(menu->create(), before ? before->handle() : nullptr);
    menu->sync();
    emit menusChanged();
}

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformmenubar.cpp, line 137, as _ZN25QQuickLabsPlatformMenuBar9setWindowEP7QWindow
inline void QQuickLabsPlatformMenuBar::setWindow(QWindow *window)
{
    if (m_window == window)
        return;

    if (m_handle)
        m_handle->handleReparent(window);

    m_window = window;
    emit windowChanged();
}

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformmenubar.cpp, line 85, as _ZN25QQuickLabsPlatformMenuBarD1Ev
inline QQuickLabsPlatformMenuBar::~QQuickLabsPlatformMenuBar()
{
    for (QQuickLabsPlatformMenu *menu : std::as_const(m_menus))
        menu->setMenuBar(nullptr);
    delete m_handle;
    m_handle = nullptr;
}

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformmenubar.cpp, line 93, as _ZNK25QQuickLabsPlatformMenuBar6handleEv
inline QPlatformMenuBar *QQuickLabsPlatformMenuBar::handle() const
{
    return m_handle;
}

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformmenubar.cpp, line 132, as _ZNK25QQuickLabsPlatformMenuBar6windowEv
inline QWindow *QQuickLabsPlatformMenuBar::window() const
{
    return m_window;
}

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformmenubar.cpp, line 231, as _ZNK25QQuickLabsPlatformMenuBar10findWindowEv
inline QWindow *QQuickLabsPlatformMenuBar::findWindow() const
{
    QObject *obj = parent();
    while (obj) {
        QWindow *window = qobject_cast<QWindow *>(obj);
        if (window)
            return window;
        QQuickItem *item = qobject_cast<QQuickItem *>(obj);
        if (item && item->window())
            return item->window();
        obj = obj->parent();
    }
    return nullptr;
}

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformmenubar.cpp, line 256, as _ZN25QQuickLabsPlatformMenuBar10data_countEP16QQmlListPropertyI7QObjectE
inline qsizetype QQuickLabsPlatformMenuBar::data_count(QQmlListProperty<QObject> *property)
{
    QQuickLabsPlatformMenuBar *menuBar = static_cast<QQuickLabsPlatformMenuBar *>(property->object);
    return menuBar->m_data.size();
}

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformmenubar.cpp, line 262, as _ZN25QQuickLabsPlatformMenuBar7data_atEP16QQmlListPropertyI7QObjectEx
inline QObject *QQuickLabsPlatformMenuBar::data_at(QQmlListProperty<QObject> *property, qsizetype index)
{
    QQuickLabsPlatformMenuBar *menuBar = static_cast<QQuickLabsPlatformMenuBar *>(property->object);
    return menuBar->m_data.value(index);
}

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformmenubar.cpp, line 268, as _ZN25QQuickLabsPlatformMenuBar10data_clearEP16QQmlListPropertyI7QObjectE
inline void QQuickLabsPlatformMenuBar::data_clear(QQmlListProperty<QObject> *property)
{
    QQuickLabsPlatformMenuBar *menuBar = static_cast<QQuickLabsPlatformMenuBar *>(property->object);
    menuBar->m_data.clear();
}

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformmenubar.cpp, line 280, as _ZN25QQuickLabsPlatformMenuBar11menus_countEP16QQmlListPropertyI22QQuickLabsPlatformMenuE
inline qsizetype QQuickLabsPlatformMenuBar::menus_count(QQmlListProperty<QQuickLabsPlatformMenu> *property)
{
    QQuickLabsPlatformMenuBar *menuBar = static_cast<QQuickLabsPlatformMenuBar *>(property->object);
    return menuBar->m_menus.size();
}

//  from ../qtdeclarative/src/labs/platform/qquicklabsplatformmenubar.cpp, line 286, as _ZN25QQuickLabsPlatformMenuBar8menus_atEP16QQmlListPropertyI22QQuickLabsPlatformMenuEx
inline QQuickLabsPlatformMenu *QQuickLabsPlatformMenuBar::menus_at(QQmlListProperty<QQuickLabsPlatformMenu> *property, qsizetype index)
{
    QQuickLabsPlatformMenuBar *menuBar = static_cast<QQuickLabsPlatformMenuBar *>(property->object);
    return menuBar->m_menus.value(index);
}
//  -----------------------------------------------------------------------

//  Only a class built on QQuickLabsPlatformMenuBar may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQQuickLabsPlatformMenuBar : QQuickLabsPlatformMenuBar {
  using QQuickLabsPlatformMenuBar::classBegin;
};

//  A QQuickLabsPlatformMenuBar that Python can take functions over in. Every QQuickLabsPlatformMenuBar
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQQuickLabsPlatformMenuBarCall0)(const void *, int *);
typedef void (*CuteQQuickLabsPlatformMenuBarCall1)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickLabsPlatformMenuBarCall2)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQQuickLabsPlatformMenuBarCall3)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickLabsPlatformMenuBarCall4)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickLabsPlatformMenuBarCall5)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickLabsPlatformMenuBarCall6)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickLabsPlatformMenuBarCall7)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQQuickLabsPlatformMenuBarCall8)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQQuickLabsPlatformMenuBar : public QQuickLabsPlatformMenuBar {
public:
  using QQuickLabsPlatformMenuBar::QQuickLabsPlatformMenuBar;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN16QQmlParserStatus10classBeginEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQmlParserStatus17componentCompleteEv")) {
      taken[1] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[2] = call;
      return true;
    }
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

  //  void QQuickLabsPlatformMenuBar::classBegin()
  void classBegin() override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickLabsPlatformMenuBarCall0 call = reinterpret_cast<CuteQQuickLabsPlatformMenuBarCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickLabsPlatformMenuBar::classBegin();
  }

  //  void QQuickLabsPlatformMenuBar::componentComplete()
  void componentComplete() override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickLabsPlatformMenuBarCall1 call = reinterpret_cast<CuteQQuickLabsPlatformMenuBarCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickLabsPlatformMenuBar::componentComplete();
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickLabsPlatformMenuBarCall2 call = reinterpret_cast<CuteQQuickLabsPlatformMenuBarCall2>(taken[2]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuickLabsPlatformMenuBarCall3 call = reinterpret_cast<CuteQQuickLabsPlatformMenuBarCall3>(taken[3]);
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
      CuteQQuickLabsPlatformMenuBarCall4 call = reinterpret_cast<CuteQQuickLabsPlatformMenuBarCall4>(taken[4]);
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
      CuteQQuickLabsPlatformMenuBarCall5 call = reinterpret_cast<CuteQQuickLabsPlatformMenuBarCall5>(taken[5]);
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
      CuteQQuickLabsPlatformMenuBarCall6 call = reinterpret_cast<CuteQQuickLabsPlatformMenuBarCall6>(taken[6]);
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
      CuteQQuickLabsPlatformMenuBarCall7 call = reinterpret_cast<CuteQQuickLabsPlatformMenuBarCall7>(taken[7]);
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
      CuteQQuickLabsPlatformMenuBarCall8 call = reinterpret_cast<CuteQQuickLabsPlatformMenuBarCall8>(taken[8]);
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
    return cuteClassMeta ? cuteClassMeta : QQuickLabsPlatformMenuBar::metaObject();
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
    return QQuickLabsPlatformMenuBar::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QQuickLabsPlatformMenuBar::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK25QQuickLabsPlatformMenuBar10metaObjectEv(
    const QQuickLabsPlatformMenuBar *self) {
  return self->metaObject();
}

//  void *QQuickLabsPlatformMenuBar::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN25QQuickLabsPlatformMenuBar11qt_metacastEPKc(
    QQuickLabsPlatformMenuBar *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QQuickLabsPlatformMenuBar::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN25QQuickLabsPlatformMenuBar11qt_metacallEN11QMetaObject4CallEiPPv(
    QQuickLabsPlatformMenuBar *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QQuickLabsPlatformMenuBar::~QQuickLabsPlatformMenuBar()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickLabsPlatformMenuBarD1Ev(
    QQuickLabsPlatformMenuBar *self) {
  delete self;
}

//  QPlatformMenuBar *QQuickLabsPlatformMenuBar::handle() const
extern "C" Q_DECL_EXPORT
QPlatformMenuBar *ritual_ZNK25QQuickLabsPlatformMenuBar6handleEv(
    const QQuickLabsPlatformMenuBar *self) {
  return self->handle();
}

//  QWindow *QQuickLabsPlatformMenuBar::window() const
extern "C" Q_DECL_EXPORT
QWindow *ritual_ZNK25QQuickLabsPlatformMenuBar6windowEv(
    const QQuickLabsPlatformMenuBar *self) {
  return self->window();
}

//  void QQuickLabsPlatformMenuBar::addMenu(QQuickLabsPlatformMenu *menu)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickLabsPlatformMenuBar7addMenuEP22QQuickLabsPlatformMenu(
    QQuickLabsPlatformMenuBar *self,
    QQuickLabsPlatformMenu *menu) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickLabsPlatformMenuBar")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "addMenu(QQuickLabsPlatformMenu *)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "addMenu(QQuickLabsPlatformMenu *)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&menu)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickLabsPlatformMenuBar::removeMenu(QQuickLabsPlatformMenu *menu)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickLabsPlatformMenuBar10removeMenuEP22QQuickLabsPlatformMenu(
    QQuickLabsPlatformMenuBar *self,
    QQuickLabsPlatformMenu *menu) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickLabsPlatformMenuBar")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "removeMenu(QQuickLabsPlatformMenu *)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "removeMenu(QQuickLabsPlatformMenu *)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&menu)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickLabsPlatformMenuBar::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickLabsPlatformMenuBar5clearEv(
    QQuickLabsPlatformMenuBar *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickLabsPlatformMenuBar")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "clear()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "clear()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickLabsPlatformMenuBar::menusChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickLabsPlatformMenuBar12menusChangedEv(
    QQuickLabsPlatformMenuBar *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickLabsPlatformMenuBar")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "menusChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "menusChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickLabsPlatformMenuBar::windowChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickLabsPlatformMenuBar13windowChangedEv(
    QQuickLabsPlatformMenuBar *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "QQuickLabsPlatformMenuBar")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "windowChanged()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "windowChanged()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void QQuickLabsPlatformMenuBar::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickLabsPlatformMenuBar10classBeginEv(
    QQuickLabsPlatformMenuBar *self) {
  self->classBegin();
}

//  void QQuickLabsPlatformMenuBar::componentComplete()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickLabsPlatformMenuBar17componentCompleteEv(
    QQuickLabsPlatformMenuBar *self) {
  self->componentComplete();
}

//  QWindow *QQuickLabsPlatformMenuBar::findWindow() const
extern "C" Q_DECL_EXPORT
QWindow *ritual_ZNK25QQuickLabsPlatformMenuBar10findWindowEv(
    const QQuickLabsPlatformMenuBar *self) {
  return self->findWindow();
}

//  qsizetype QQuickLabsPlatformMenuBar::data_count(QQmlListProperty<QObject>
//      *property)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN25QQuickLabsPlatformMenuBar10data_countEP16QQmlListPropertyI7QObjectE(
    QQmlListProperty<QObject> *property) {
  return QQuickLabsPlatformMenuBar::data_count(property);
}

//  QObject *QQuickLabsPlatformMenuBar::data_at(QQmlListProperty<QObject>
//      *property, qsizetype index)
extern "C" Q_DECL_EXPORT
QObject *ritual_ZN25QQuickLabsPlatformMenuBar7data_atEP16QQmlListPropertyI7QObjectEx(
    QQmlListProperty<QObject> *property,
    qsizetype index) {
  return QQuickLabsPlatformMenuBar::data_at(property, index);
}

//  void QQuickLabsPlatformMenuBar::data_clear(QQmlListProperty<QObject>
//      *property)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickLabsPlatformMenuBar10data_clearEP16QQmlListPropertyI7QObjectE(
    QQmlListProperty<QObject> *property) {
  QQuickLabsPlatformMenuBar::data_clear(property);
}

//  qsizetype QQuickLabsPlatformMenuBar::menus_count(QQmlListProperty<QQuickL
//      absPlatformMenu> *property)
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN25QQuickLabsPlatformMenuBar11menus_countEP16QQmlListPropertyI22QQuickLabsPlatformMenuE(
    QQmlListProperty<QQuickLabsPlatformMenu> *property) {
  return QQuickLabsPlatformMenuBar::menus_count(property);
}

//  QQuickLabsPlatformMenu *QQuickLabsPlatformMenuBar::menus_at(QQmlListPrope
//      rty<QQuickLabsPlatformMenu> *property, qsizetype index)
extern "C" Q_DECL_EXPORT
QQuickLabsPlatformMenu *ritual_ZN25QQuickLabsPlatformMenuBar8menus_atEP16QQmlListPropertyI22QQuickLabsPlatformMenuEx(
    QQmlListProperty<QQuickLabsPlatformMenu> *property,
    qsizetype index) {
  return QQuickLabsPlatformMenuBar::menus_at(property, index);
}

//  QQuickLabsPlatformMenuBar as the QQmlParserStatus it is built on
extern "C" Q_DECL_EXPORT
QQmlParserStatus *ritual_cast_QQuickLabsPlatformMenuBar_QQmlParserStatus(
    QQuickLabsPlatformMenuBar *self) {
  return static_cast<QQmlParserStatus *>(self);
}

//  a Python function taken by a CuteQQuickLabsPlatformMenuBar, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickLabsPlatformMenuBar(
    QQuickLabsPlatformMenuBar *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickLabsPlatformMenuBar *>(self)->take(key, call);
}

//  the method list moc wrote for QQuickLabsPlatformMenuBar, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QQuickLabsPlatformMenuBar() {
  return &QQuickLabsPlatformMenuBar::staticMetaObject;
}

//  void QQuickLabsPlatformMenuBar::classBegin()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN25QQuickLabsPlatformMenuBar10classBeginEv(
    QQuickLabsPlatformMenuBar *self) {
  static_cast<OwnQQuickLabsPlatformMenuBar *>(self)->OwnQQuickLabsPlatformMenuBar::classBegin();
}

//  a QQmlListProperty<QObject> a ritual of QQuickLabsPlatformMenuBar gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQuickLabsPlatformMenuBar__QQmlListProperty_QObject(
    QQmlListProperty<QObject> *self) {
  delete self;
}

//  a QQmlListProperty<QQuickLabsPlatformMenu> a ritual of
//      QQuickLabsPlatformMenuBar gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQuickLabsPlatformMenuBar__QQmlListProperty_QQuickLabsPlatformMenu(
    QQmlListProperty<QQuickLabsPlatformMenu> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qobject.h>
#include <QtLabsPlatform/6.12.0/QtLabsPlatform/private/qquicklabsplatformmenu_p.h>
#include <QtCore/qlist.h>

//  reads the data member bool QQuickLabsPlatformMenuBar::m_complete
extern "C" Q_DECL_EXPORT
bool ritual_get_25QQuickLabsPlatformMenuBar10m_complete(
    QQuickLabsPlatformMenuBar *self) {
  return self->m_complete;
}

//  writes the data member bool QQuickLabsPlatformMenuBar::m_complete
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickLabsPlatformMenuBar10m_complete(
    QQuickLabsPlatformMenuBar *self,
    bool value) {
  self->m_complete = value;
}

//  reads the data member QWindow * QQuickLabsPlatformMenuBar::m_window
extern "C" Q_DECL_EXPORT
QWindow *ritual_get_25QQuickLabsPlatformMenuBar8m_window(
    QQuickLabsPlatformMenuBar *self) {
  return self->m_window;
}

//  writes the data member QWindow * QQuickLabsPlatformMenuBar::m_window
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickLabsPlatformMenuBar8m_window(
    QQuickLabsPlatformMenuBar *self,
    QWindow *value) {
  self->m_window = value;
}

//  reads the data member QList<QObject *> QQuickLabsPlatformMenuBar::m_data
extern "C" Q_DECL_EXPORT
QList<QObject *> *ritual_get_25QQuickLabsPlatformMenuBar6m_data(
    QQuickLabsPlatformMenuBar *self) {
  return &self->m_data;
}

//  writes the data member QList<QObject *> QQuickLabsPlatformMenuBar::m_data
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickLabsPlatformMenuBar6m_data(
    QQuickLabsPlatformMenuBar *self,
    const QList<QObject *> *value) {
  self->m_data = *value;
}

//  reads the data member QList<QQuickLabsPlatformMenu *>
//      QQuickLabsPlatformMenuBar::m_menus
extern "C" Q_DECL_EXPORT
QList<QQuickLabsPlatformMenu *> *ritual_get_25QQuickLabsPlatformMenuBar7m_menus(
    QQuickLabsPlatformMenuBar *self) {
  return &self->m_menus;
}

//  writes the data member QList<QQuickLabsPlatformMenu *>
//      QQuickLabsPlatformMenuBar::m_menus
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickLabsPlatformMenuBar7m_menus(
    QQuickLabsPlatformMenuBar *self,
    const QList<QQuickLabsPlatformMenu *> *value) {
  self->m_menus = *value;
}

//  reads the data member QPlatformMenuBar *
//      QQuickLabsPlatformMenuBar::m_handle
extern "C" Q_DECL_EXPORT
QPlatformMenuBar *ritual_get_25QQuickLabsPlatformMenuBar8m_handle(
    QQuickLabsPlatformMenuBar *self) {
  return self->m_handle;
}

//  writes the data member QPlatformMenuBar *
//      QQuickLabsPlatformMenuBar::m_handle
extern "C" Q_DECL_EXPORT
void ritual_set_25QQuickLabsPlatformMenuBar8m_handle(
    QQuickLabsPlatformMenuBar *self,
    QPlatformMenuBar *value) {
  self->m_handle = value;
}
