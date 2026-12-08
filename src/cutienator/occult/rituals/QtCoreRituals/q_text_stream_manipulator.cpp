//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/qtextstream.h, Qt 6.12.0. Edited by hand on 2026-11-25: added by
//  hand, rituals for functions the generator leaves out: 2. Kept as it is
//  when the generator runs again.
#include <QtCore/qtextstream.h>
#include <cstring>

//  void QTextStreamManipulator::exec(QTextStream &s)
extern "C" Q_DECL_EXPORT
void ritual_ZN22QTextStreamManipulator4execER11QTextStream(
    QTextStreamManipulator *self,
    QTextStream *s) {
  self->exec(*s);
}

//  QTextStreamManipulator::~QTextStreamManipulator()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QTextStreamManipulatorD1Ev(QTextStreamManipulator *self) {
  delete self;
}

//  QTextStreamManipulator::QTextStreamManipulator(QTSMFI m, int a)
extern "C" Q_DECL_EXPORT
QTextStreamManipulator *ritual_ZN22QTextStreamManipulatorC2EM11QTextStreamFviEi(
    const char *m,
    int a) {
  static const struct {
    const char *name;
    QTSMFI member;
  } known[] = {
      {"setFieldWidth", &QTextStream::setFieldWidth},
      {"setIntegerBase", &QTextStream::setIntegerBase},
      {"setRealNumberPrecision", &QTextStream::setRealNumberPrecision},
  };
  for (const auto &one : known) {
    if (!std::strcmp(one.name, m)) {
      return new QTextStreamManipulator(one.member, a);
    }
  }
  qFatal("no member function named %s here", m);
}

//  QTextStreamManipulator::QTextStreamManipulator(QTSMFC m, QChar c)
extern "C" Q_DECL_EXPORT
QTextStreamManipulator *ritual_ZN22QTextStreamManipulatorC2EM11QTextStreamFv5QCharES1_(
    const char *m,
    const QChar *c) {
  static const struct {
    const char *name;
    QTSMFC member;
  } known[] = {
      {"setPadChar", &QTextStream::setPadChar},
  };
  for (const auto &one : known) {
    if (!std::strcmp(one.name, m)) {
      return new QTextStreamManipulator(one.member, *c);
    }
  }
  qFatal("no member function named %s here", m);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qchar.h>

//  QTextStreamManipulator::QTextStreamManipulator(const
//      QTextStreamManipulator &other)
extern "C" Q_DECL_EXPORT
QTextStreamManipulator *ritual_ZN22QTextStreamManipulatorC1ERKS_(
    const QTextStreamManipulator *other) {
  return new QTextStreamManipulator(*other);
}





//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTextStreamManipulator, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextStreamManipulator() {
  return new QMetaType(QMetaType::fromType<QTextStreamManipulator>());
}
