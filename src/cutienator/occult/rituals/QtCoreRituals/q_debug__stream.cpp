//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qdebug.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qdebug.h>
#include <QtCore/qstring.h>

//  QDebug::Stream::Stream(QIODevice *device)
extern "C" Q_DECL_EXPORT
QDebug::Stream *ritual_ZN6QDebug6StreamC1EP9QIODevice(QIODevice *device) {
  return new QDebug::Stream(device);
}

//  QDebug::Stream::Stream(QString *string)
extern "C" Q_DECL_EXPORT
QDebug::Stream *ritual_ZN6QDebug6StreamC1EP7QString(QString *string) {
  return new QDebug::Stream(string);
}

//  QDebug::Stream::Stream(QByteArray *ba)
extern "C" Q_DECL_EXPORT
QDebug::Stream *ritual_ZN6QDebug6StreamC1EP10QByteArray(QByteArray *ba) {
  return new QDebug::Stream(ba);
}

//  QDebug::Stream::Stream(QtMsgType t)
extern "C" Q_DECL_EXPORT
QDebug::Stream *ritual_ZN6QDebug6StreamC1E9QtMsgType(QtMsgType t) {
  return new QDebug::Stream(t);
}

//  reads the data member QString QDebug::Stream::buffer
extern "C" Q_DECL_EXPORT
QString *ritual_get_6QDebug6Stream6buffer(QDebug::Stream *self) {
  return new QString(self->buffer);
}

//  writes the data member QString QDebug::Stream::buffer
extern "C" Q_DECL_EXPORT
void ritual_set_6QDebug6Stream6buffer(
    QDebug::Stream *self,
    const QString *value) {
  self->buffer = *value;
}

//  reads the data member int QDebug::Stream::ref
extern "C" Q_DECL_EXPORT
int ritual_get_6QDebug6Stream3ref(QDebug::Stream *self) {
  return self->ref;
}

//  writes the data member int QDebug::Stream::ref
extern "C" Q_DECL_EXPORT
void ritual_set_6QDebug6Stream3ref(QDebug::Stream *self, int value) {
  self->ref = value;
}

//  reads the data member QtMsgType QDebug::Stream::type
extern "C" Q_DECL_EXPORT
QtMsgType ritual_get_6QDebug6Stream4type(QDebug::Stream *self) {
  return self->type;
}

//  writes the data member QtMsgType QDebug::Stream::type
extern "C" Q_DECL_EXPORT
void ritual_set_6QDebug6Stream4type(QDebug::Stream *self, QtMsgType value) {
  self->type = value;
}

//  reads the data member bool QDebug::Stream::space
extern "C" Q_DECL_EXPORT
bool ritual_get_6QDebug6Stream5space(QDebug::Stream *self) {
  return self->space;
}

//  writes the data member bool QDebug::Stream::space
extern "C" Q_DECL_EXPORT
void ritual_set_6QDebug6Stream5space(QDebug::Stream *self, bool value) {
  self->space = value;
}

//  reads the data member bool QDebug::Stream::noQuotes
extern "C" Q_DECL_EXPORT
bool ritual_get_6QDebug6Stream8noQuotes(QDebug::Stream *self) {
  return self->noQuotes;
}

//  writes the data member bool QDebug::Stream::noQuotes
extern "C" Q_DECL_EXPORT
void ritual_set_6QDebug6Stream8noQuotes(QDebug::Stream *self, bool value) {
  self->noQuotes = value;
}

//  reads the data member bool QDebug::Stream::message_output
extern "C" Q_DECL_EXPORT
bool ritual_get_6QDebug6Stream14message_output(QDebug::Stream *self) {
  return self->message_output;
}

//  writes the data member bool QDebug::Stream::message_output
extern "C" Q_DECL_EXPORT
void ritual_set_6QDebug6Stream14message_output(
    QDebug::Stream *self,
    bool value) {
  self->message_output = value;
}

//  reads the data member int QDebug::Stream::verbosity
extern "C" Q_DECL_EXPORT
int ritual_get_6QDebug6Stream9verbosity(QDebug::Stream *self) {
  return self->verbosity;
}

//  writes the data member int QDebug::Stream::verbosity
extern "C" Q_DECL_EXPORT
void ritual_set_6QDebug6Stream9verbosity(QDebug::Stream *self, int value) {
  self->verbosity = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QDebug::Stream, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QDebug_Stream() {
  return new QMetaType(QMetaType::fromType<QDebug::Stream>());
}
