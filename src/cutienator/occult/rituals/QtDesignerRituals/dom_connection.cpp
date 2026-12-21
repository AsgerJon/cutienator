//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomConnection, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomConnection::DomConnection()
extern "C" Q_DECL_EXPORT
DomConnection *ritual_cute_dom_connection_new() {
  return new DomConnection();
}

//  DomConnection::~DomConnection()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_connection_delete(DomConnection *self) {
  delete self;
}

//  void DomConnection::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_connection_read(
    DomConnection *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomConnection::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_connection_write(
    const DomConnection *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QString DomConnection::elementSender() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_connection_elementSender(
    const DomConnection *self) {
  return new QString(self->elementSender());
}

//  void DomConnection::setElementSender(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_connection_setElementSender(
    DomConnection *self,
    const QString *a) {
  self->setElementSender(*a);
}

//  bool DomConnection::hasElementSender() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_connection_hasElementSender(const DomConnection *self) {
  return self->hasElementSender();
}

//  void DomConnection::clearElementSender()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_connection_clearElementSender(DomConnection *self) {
  self->clearElementSender();
}

//  QString DomConnection::elementSignal() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_connection_elementSignal(
    const DomConnection *self) {
  return new QString(self->elementSignal());
}

//  void DomConnection::setElementSignal(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_connection_setElementSignal(
    DomConnection *self,
    const QString *a) {
  self->setElementSignal(*a);
}

//  bool DomConnection::hasElementSignal() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_connection_hasElementSignal(const DomConnection *self) {
  return self->hasElementSignal();
}

//  void DomConnection::clearElementSignal()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_connection_clearElementSignal(DomConnection *self) {
  self->clearElementSignal();
}

//  QString DomConnection::elementReceiver() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_connection_elementReceiver(
    const DomConnection *self) {
  return new QString(self->elementReceiver());
}

//  void DomConnection::setElementReceiver(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_connection_setElementReceiver(
    DomConnection *self,
    const QString *a) {
  self->setElementReceiver(*a);
}

//  bool DomConnection::hasElementReceiver() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_connection_hasElementReceiver(
    const DomConnection *self) {
  return self->hasElementReceiver();
}

//  void DomConnection::clearElementReceiver()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_connection_clearElementReceiver(DomConnection *self) {
  self->clearElementReceiver();
}

//  QString DomConnection::elementSlot() const
extern "C" Q_DECL_EXPORT
QString *ritual_cute_dom_connection_elementSlot(const DomConnection *self) {
  return new QString(self->elementSlot());
}

//  void DomConnection::setElementSlot(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_connection_setElementSlot(
    DomConnection *self,
    const QString *a) {
  self->setElementSlot(*a);
}

//  bool DomConnection::hasElementSlot() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_connection_hasElementSlot(const DomConnection *self) {
  return self->hasElementSlot();
}

//  void DomConnection::clearElementSlot()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_connection_clearElementSlot(DomConnection *self) {
  self->clearElementSlot();
}

//  DomConnectionHints * DomConnection::elementHints() const
extern "C" Q_DECL_EXPORT
DomConnectionHints *ritual_cute_dom_connection_elementHints(
    const DomConnection *self) {
  return self->elementHints();
}

//  DomConnectionHints * DomConnection::takeElementHints()
extern "C" Q_DECL_EXPORT
DomConnectionHints *ritual_cute_dom_connection_takeElementHints(
    DomConnection *self) {
  return self->takeElementHints();
}

//  void DomConnection::setElementHints(DomConnectionHints *a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_connection_setElementHints(
    DomConnection *self,
    DomConnectionHints *a) {
  self->setElementHints(a);
}

//  bool DomConnection::hasElementHints() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_dom_connection_hasElementHints(const DomConnection *self) {
  return self->hasElementHints();
}

//  void DomConnection::clearElementHints()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_connection_clearElementHints(DomConnection *self) {
  self->clearElementHints();
}
