//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgadaptationlayer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgadaptationlayer_p.h>
#include <QtCore/qlist.h>
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  A QSGDistanceFieldGlyphConsumer that Python can take functions over in. Every QSGDistanceFieldGlyphConsumer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQSGDistanceFieldGlyphConsumerCall0)(const void *, const QList<quint32> *, int *);
class CuteQSGDistanceFieldGlyphConsumer : public QSGDistanceFieldGlyphConsumer {
public:
  using QSGDistanceFieldGlyphConsumer::QSGDistanceFieldGlyphConsumer;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN29QSGDistanceFieldGlyphConsumer16invalidateGlyphsERK5QListIjE")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  void QSGDistanceFieldGlyphConsumer::invalidateGlyphs(const
  //      QList<quint32> &glyphs)
  void invalidateGlyphs(const QList<quint32> &glyphs) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSGDistanceFieldGlyphConsumerCall0 cuteCall = reinterpret_cast<CuteQSGDistanceFieldGlyphConsumerCall0>(taken[0]);
      cuteCall(this, &glyphs, &cuteHandled);
      if (cuteHandled) return;
    }
  }
};

//  QSGDistanceFieldGlyphConsumer::~QSGDistanceFieldGlyphConsumer()
extern "C" Q_DECL_EXPORT
void ritual_ZN29QSGDistanceFieldGlyphConsumerD1Ev(
    QSGDistanceFieldGlyphConsumer *self) {
  delete self;
}

//  void QSGDistanceFieldGlyphConsumer::invalidateGlyphs(const QList<quint32>
//      &glyphs)
extern "C" Q_DECL_EXPORT
void ritual_ZN29QSGDistanceFieldGlyphConsumer16invalidateGlyphsERK5QListIjE(
    QSGDistanceFieldGlyphConsumer *self,
    const QList<quint32> *glyphs) {
  self->invalidateGlyphs(*glyphs);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtQml/QtQml>
#include <QtQml/private/qintrusivelist_p.h>

//  reads the data member QIntrusiveListNode
//      QSGDistanceFieldGlyphConsumer::node
extern "C" Q_DECL_EXPORT
QIntrusiveListNode *ritual_get_29QSGDistanceFieldGlyphConsumer4node(
    QSGDistanceFieldGlyphConsumer *self) {
  return &self->node;
}

//  writes the data member QIntrusiveListNode
//      QSGDistanceFieldGlyphConsumer::node
extern "C" Q_DECL_EXPORT
void ritual_set_29QSGDistanceFieldGlyphConsumer4node(
    QSGDistanceFieldGlyphConsumer *self,
    const QIntrusiveListNode *value) {
  self->node = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  QSGDistanceFieldGlyphConsumer::QSGDistanceFieldGlyphConsumer()
extern "C" Q_DECL_EXPORT
QSGDistanceFieldGlyphConsumer *ritual_ZN29QSGDistanceFieldGlyphConsumerC1Ev() {
  return new CuteQSGDistanceFieldGlyphConsumer();
}

//  a Python function taken by a CuteQSGDistanceFieldGlyphConsumer, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSGDistanceFieldGlyphConsumer(
    QSGDistanceFieldGlyphConsumer *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSGDistanceFieldGlyphConsumer *>(self)->take(key, call);
}

//  the QMetaType of QSGDistanceFieldGlyphConsumer, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGDistanceFieldGlyphConsumer() {
  return new QMetaType(QMetaType::fromType<QSGDistanceFieldGlyphConsumer>());
}
