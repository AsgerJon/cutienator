//  Written by hand on 2026-12-17, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt leaves what a page asks for, as the
//  request of 'javaScriptDialogRequested', to the garbage collector of QML:
//  it goes as soon as no variable of QML has it. A cute object in front of
//  it is no such variable, so it holds it by a value of QML, the way
//  'property var held: request' does, for as long as Python has it.
#include <QtWebEngineQuick/QtWebEngineQuick>
#include <QtCore/qcoreapplication.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qobject.h>
#include <QtCore/qthread.h>
#include <QtQml/qjsengine.h>
#include <QtQml/qjsvalue.h>

//  Gives a value of QML that has a request, or nothing where QML's garbage
//      collector leaves it alone: it has a parent, or no engine
extern "C" Q_DECL_EXPORT
QJSValue *ritual_cute_web_request_hold(QObject *request) {
  QJSEngine *engine = qjsEngine(request);
  if (!engine || request->parent())
    return nullptr;
  return new QJSValue(engine->newQObject(request));
}

//  Lets go of one 'ritual_cute_web_request_hold' gave. Python may let go of
//      an object on any thread, and a value of QML goes on the one of its
//      engine, which is that of the program
extern "C" Q_DECL_EXPORT
void ritual_cute_web_request_let_go(QJSValue *held) {
  QCoreApplication *app = QCoreApplication::instance();
  if (!app || app->thread() == QThread::currentThread()) {
    delete held;
    return;
  }
  QMetaObject::invokeMethod(
      app, [held]() { delete held; }, Qt::QueuedConnection);
}
