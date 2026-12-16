//  Written by hand on 2026-12-16, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QQuickWebEngineFrame in
//  QtWebEngineQuick/private/qquickwebengineframe_p.h: a QWebEngineFrame
//  with nothing more in it, whose functions find the engine of QML the view
//  is in. 'mainFrame' of QQuickWebEngineView hands them out, by value. They
//  are called by the names its meta object gives, and copied by its
//  QMetaType, so nothing here needs that header.
#include <QtWebEngineQuick/QtWebEngineQuick>
#include <QtWebEngineCore/qwebengineframe.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qmetatype.h>
#include <QtCore/qstring.h>
#include <QtQml/qjsvalue.h>

static QMetaType cuteWebFrameType() {
  return QMetaType::fromName("QQuickWebEngineFrame");
}

//  Calls a function of the frame by its signature: one Qt declares in the
//  class itself, after those of QWebEngineFrame.
static void cuteWebFrameRun(
    void *self, const char *signature, QGenericArgument first,
    QGenericArgument second = QGenericArgument(),
    QGenericArgument third = QGenericArgument()) {
  const QMetaObject *meta = cuteWebFrameType().metaObject();
  meta->method(meta->indexOfMethod(signature)).invokeOnGadget(
      self, first, second, third);
}

//  ~QQuickWebEngineFrame()
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_web_frame_remove(void *self) {
  cuteWebFrameType().destroy(self);
}

//  QQuickWebEngineFrame(const QQuickWebEngineFrame &other)
extern "C" Q_DECL_EXPORT
void *ritual_cute_quick_web_frame_copy(const void *other) {
  return cuteWebFrameType().create(other);
}

//  void QQuickWebEngineFrame::runJavaScript(const QString &script, quint32
//      worldId, const QJSValue &callback)
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_web_frame_run_java_script(
    void *self,
    const QString *script,
    uint worldId,
    const QJSValue *callback) {
  cuteWebFrameRun(
      self, "runJavaScript(QString,uint,QJSValue)",
      QGenericArgument("QString", script),
      QGenericArgument("uint", &worldId),
      QGenericArgument("QJSValue", callback));
}

//  void QQuickWebEngineFrame::printToPdf(const QJSValue &callback)
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_web_frame_print_to_pdf(
    void *self,
    const QJSValue *callback) {
  cuteWebFrameRun(
      self, "printToPdf(QJSValue)", QGenericArgument("QJSValue", callback));
}

//  the QMetaType of QQuickWebEngineFrame
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQuickWebEngineFrame() {
  return new QMetaType(cuteWebFrameType());
}
