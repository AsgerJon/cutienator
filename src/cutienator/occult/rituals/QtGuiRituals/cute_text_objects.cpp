//  Written by hand on 2026-12-23 (the ledger's P222); see
//  bin/dev_tooling/by_hand.txt. Objects a program draws inside a text: Qt
//  takes a QObject that is a QTextObjectInterface as well, one C++ object of
//  both, and an object of 'class Star(QObject, QTextObjectInterface)' has
//  two. See 'QAbstractTextDocumentLayout.registerHandler'.
#include <QtGui/qtguiglobal.h>
#include <QtCore/qhash.h>
#include <QtCore/qmutex.h>
#include <QtCore/qobject.h>
#include <QtCore/qpointer.h>
#include <QtGui/qabstracttextdocumentlayout.h>
#include <QtGui/qtextformat.h>
#include <QtGui/qtextobject.h>

#include <cstring>

namespace {

//  What Qt is given for such an object: it is both, and hands on what Qt
//  asks of the one to the QTextObjectInterface of the object. It goes as the
//  QObject of the object goes, and the layouts let go of it then, as Qt has
//  it for any.
class CuteTextObject final : public QObject, public QTextObjectInterface {
public:
  CuteTextObject(QObject *component, QTextObjectInterface *interface)
      : drawing(interface), of(component) {}

  void *qt_metacast(const char *name) override {
    if (name && !std::strcmp(
        name, qobject_interface_iid<QTextObjectInterface *>()))
      return static_cast<QTextObjectInterface *>(this);
    return QObject::qt_metacast(name);
  }

  QSizeF intrinsicSize(
      QTextDocument *doc,
      int posInDocument,
      const QTextFormat &format) override {
    return drawing->intrinsicSize(doc, posInDocument, format);
  }

  void drawObject(
      QPainter *painter,
      const QRectF &rect,
      QTextDocument *doc,
      int posInDocument,
      const QTextFormat &format) override {
    drawing->drawObject(painter, rect, doc, posInDocument, format);
  }

  //  Python never removes it once it was handed over: see '_giveAddress'.
  QTextObjectInterface *const drawing;
  QObject *const of;
};

Q_GLOBAL_STATIC(QMutex, cuteTextObjectLock)
typedef QHash<const QObject *, CuteTextObject *> CuteTextObjects;
Q_GLOBAL_STATIC(CuteTextObjects, cuteTextObjects)

}  // namespace

//  Has a layout draw the objects of a type by an object of a program: by its
//  QObject alone where 'drawing' is nothing, as C++ does. False where that
//  one is no QTextObjectInterface, which Qt passes over without a word.
extern "C" Q_DECL_EXPORT
bool ritual_cute_text_object_register(
    QAbstractTextDocumentLayout *self,
    int objectType,
    QObject *component,
    QTextObjectInterface *drawing) {
  if (!drawing) {
    if (!qobject_cast<QTextObjectInterface *>(component))
      return false;
    self->registerHandler(objectType, component);
    return true;
  }
  CuteTextObject *made = nullptr;
  {
    const QMutexLocker held(cuteTextObjectLock());
    made = cuteTextObjects()->value(component);
    if (!made) {
      made = new CuteTextObject(component, drawing);
      cuteTextObjects()->insert(component, made);
      QObject::connect(component, &QObject::destroyed, made, [made] {
        {
          const QMutexLocker held(cuteTextObjectLock());
          cuteTextObjects()->remove(made->of);
        }
        delete made;
      }, Qt::DirectConnection);
    }
  }
  self->registerHandler(objectType, made);
  return true;
}

//  Has a layout let go of it, by what Qt was given for it.
extern "C" Q_DECL_EXPORT
void ritual_cute_text_object_unregister(
    QAbstractTextDocumentLayout *self,
    int objectType,
    QObject *component) {
  QObject *made = nullptr;
  {
    const QMutexLocker held(cuteTextObjectLock());
    made = cuteTextObjects()->value(component);
  }
  self->unregisterHandler(objectType, made ? made : component);
}

//  What a layout draws the objects of a type by, the QTextObjectInterface of
//  the object of a program for one of these.
extern "C" Q_DECL_EXPORT
QTextObjectInterface *ritual_cute_text_object_handler(
    const QAbstractTextDocumentLayout *self,
    int objectType) {
  QTextObjectInterface *found = self->handlerForObject(objectType);
  auto *made = dynamic_cast<CuteTextObject *>(found);
  return made ? made->drawing : found;
}
