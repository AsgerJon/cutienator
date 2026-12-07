//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtextobject_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/qtextobject.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtextobject_p.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QTextObjectPrivate that Python can take functions over in. Every QTextObjectPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQTextObjectPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQTextObjectPrivate : public QTextObjectPrivate {
public:
  using QTextObjectPrivate::QTextObjectPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQTextObjectPrivateCall0 cuteCall = reinterpret_cast<CuteQTextObjectPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QTextObject *QTextObjectPrivate::q_func()
extern "C" Q_DECL_EXPORT
QTextObject *ritual_ZN18QTextObjectPrivate6q_funcEv(
    QTextObjectPrivate *self) {
  return self->q_func();
}

//  const QTextObject *QTextObjectPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QTextObject *ritual_ZNK18QTextObjectPrivate6q_funcEv(
    const QTextObjectPrivate *self) {
  return self->q_func();
}

//  QTextObjectPrivate::QTextObjectPrivate(QTextDocument *doc)
extern "C" Q_DECL_EXPORT
QTextObjectPrivate *ritual_ZN18QTextObjectPrivateC1EP13QTextDocument(
    QTextDocument *doc) {
  return new CuteQTextObjectPrivate(doc);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QTextDocumentPrivate *
//      QTextObjectPrivate::pieceTable
extern "C" Q_DECL_EXPORT
QTextDocumentPrivate *ritual_get_18QTextObjectPrivate10pieceTable(
    QTextObjectPrivate *self) {
  return self->pieceTable;
}

//  writes the data member QTextDocumentPrivate *
//      QTextObjectPrivate::pieceTable
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextObjectPrivate10pieceTable(
    QTextObjectPrivate *self,
    QTextDocumentPrivate *value) {
  self->pieceTable = value;
}

//  reads the data member int QTextObjectPrivate::objectIndex
extern "C" Q_DECL_EXPORT
int ritual_get_18QTextObjectPrivate11objectIndex(QTextObjectPrivate *self) {
  return self->objectIndex;
}

//  writes the data member int QTextObjectPrivate::objectIndex
extern "C" Q_DECL_EXPORT
void ritual_set_18QTextObjectPrivate11objectIndex(
    QTextObjectPrivate *self,
    int value) {
  self->objectIndex = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQTextObjectPrivate, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QTextObjectPrivate(
    QTextObjectPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQTextObjectPrivate *>(self)->take(key, call);
}

//  the QMetaType of QTextObjectPrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextObjectPrivate() {
  return new QMetaType(QMetaType::fromType<QTextObjectPrivate>());
}
