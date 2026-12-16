//  Written by hand on 2026-12-16, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QQuickWebEngineScriptCollection
//  in QtWebEngineQuick/private/qquickwebenginescriptcollection_p.h. The
//  public function QQuickWebEngineProfile::userScripts hands its objects to
//  a program: an eldritch class. Its functions are called by their names and
//  its 'collection' is read and set by the property, all of which its meta
//  object has, so nothing here needs that header.
#include <QtWebEngineQuick/QtWebEngineQuick>
#include <QtWebEngineCore/qwebenginescript.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qobject.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>

//  bool QQuickWebEngineScriptCollection::contains(const QWebEngineScript
//      &value) const
extern "C" Q_DECL_EXPORT
bool ritual_cute_quick_web_scripts_contains(
    QObject *self,
    const QWebEngineScript *value) {
  bool out = false;
  QMetaObject::invokeMethod(
      self, "contains", Qt::DirectConnection, Q_RETURN_ARG(bool, out),
      Q_ARG(QWebEngineScript, *value));
  return out;
}

//  QList<QWebEngineScript> QQuickWebEngineScriptCollection::find(const
//      QString &name) const
extern "C" Q_DECL_EXPORT
QList<QWebEngineScript> *ritual_cute_quick_web_scripts_find(
    QObject *self,
    const QString *name) {
  QList<QWebEngineScript> out;
  QMetaObject::invokeMethod(
      self, "find", Qt::DirectConnection,
      Q_RETURN_ARG(QList<QWebEngineScript>, out), Q_ARG(QString, *name));
  return new QList<QWebEngineScript>(out);
}

//  QList<QWebEngineScript> QQuickWebEngineScriptCollection::collection()
//      const
extern "C" Q_DECL_EXPORT
QList<QWebEngineScript> *ritual_cute_quick_web_scripts_collection(
    const QObject *self) {
  return new QList<QWebEngineScript>(
      self->property("collection").value<QList<QWebEngineScript>>());
}

//  void QQuickWebEngineScriptCollection::setCollection(const
//      QList<QWebEngineScript> &scripts)
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_web_scripts_set_collection(
    QObject *self,
    const QList<QWebEngineScript> *scripts) {
  self->setProperty("collection", QVariant::fromValue(*scripts));
}

//  void QQuickWebEngineScriptCollection::insert(const QWebEngineScript &)
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_web_scripts_insert(
    QObject *self,
    const QWebEngineScript *script) {
  QMetaObject::invokeMethod(
      self, "insert", Qt::DirectConnection,
      Q_ARG(QWebEngineScript, *script));
}

//  void QQuickWebEngineScriptCollection::insert(const
//      QList<QWebEngineScript> &list)
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_web_scripts_insert_list(
    QObject *self,
    const QList<QWebEngineScript> *list) {
  QMetaObject::invokeMethod(
      self, "insert", Qt::DirectConnection,
      Q_ARG(QList<QWebEngineScript>, *list));
}

//  bool QQuickWebEngineScriptCollection::remove(const QWebEngineScript &)
extern "C" Q_DECL_EXPORT
bool ritual_cute_quick_web_scripts_remove(
    QObject *self,
    const QWebEngineScript *script) {
  bool out = false;
  QMetaObject::invokeMethod(
      self, "remove", Qt::DirectConnection, Q_RETURN_ARG(bool, out),
      Q_ARG(QWebEngineScript, *script));
  return out;
}

//  void QQuickWebEngineScriptCollection::clear()
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_web_scripts_clear(QObject *self) {
  QMetaObject::invokeMethod(self, "clear", Qt::DirectConnection);
}

//  void QQuickWebEngineScriptCollection::collectionChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_web_scripts_collection_changed(QObject *self) {
  QMetaObject::invokeMethod(
      self, "collectionChanged", Qt::DirectConnection);
}
