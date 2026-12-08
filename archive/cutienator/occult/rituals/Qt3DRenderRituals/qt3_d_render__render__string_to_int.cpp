//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/stringtoint_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/stringtoint_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlatin1stringview.h>

//  int Qt3DRender::Render::StringToInt::lookupId(const QString &str)
extern "C" Q_DECL_EXPORT
int ritual_ZN10Qt3DRender6Render11StringToInt8lookupIdERK7QString(
    const QString *str) {
  return Qt3DRender::Render::StringToInt::lookupId(*str);
}

//  int Qt3DRender::Render::StringToInt::lookupId(QLatin1String str)
extern "C" Q_DECL_EXPORT
int ritual_ZN10Qt3DRender6Render11StringToInt8lookupIdE13QLatin1String(
    const QLatin1String *str) {
  return Qt3DRender::Render::StringToInt::lookupId(*str);
}

//  QString Qt3DRender::Render::StringToInt::lookupString(int idx)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10Qt3DRender6Render11StringToInt12lookupStringEi(int idx) {
  return new QString(Qt3DRender::Render::StringToInt::lookupString(idx));
}

//  Qt3DRender::Render::StringToInt::~StringToInt()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender6Render11StringToIntD1Ev(
    Qt3DRender::Render::StringToInt *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  Qt3DRender::Render::StringToInt::StringToInt()
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::StringToInt *ritual_ZN10Qt3DRender6Render11StringToIntC1Ev() {
  return new Qt3DRender::Render::StringToInt();
}

//  Qt3DRender::Render::StringToInt::StringToInt(const
//      Qt3DRender::Render::StringToInt &other)
extern "C" Q_DECL_EXPORT
Qt3DRender::Render::StringToInt *ritual_ZN10Qt3DRender6Render11StringToIntC1ERKS1_(
    const Qt3DRender::Render::StringToInt *other) {
  return new Qt3DRender::Render::StringToInt(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::Render::StringToInt, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_Render_StringToInt() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::Render::StringToInt>());
}
